"""CRM Alert Agent: Assembles, audits, and dispatches CRM push/pull alert payloads."""

import logging
from datetime import datetime, timezone, timedelta
from typing import List, Dict, Any, Optional
from patient_finding_agent.schemas import (
    CRMAlertPayload,
    ScoringResult,
    PriorityTier,
    ReviewStatus,
)
from patient_finding_agent.explanations import ExplanationAgent
from patient_finding_agent.next_best_action import NextBestActionAgent
from patient_finding_agent.governance import GovernanceGuardrail

logger = logging.getLogger("PatientFindingAgent.CRMAlerts")


class CRMAlertAgent:
    """Formats and dispatches CRM payloads for field and inside sales teams."""

    def __init__(
        self,
        explanation_agent: ExplanationAgent,
        nba_agent: NextBestActionAgent,
        governance_guardrail: GovernanceGuardrail,
    ):
        self.explanation_agent = explanation_agent
        self.nba_agent = nba_agent
        self.governance_guardrail = governance_guardrail
        self.alerts_store: Dict[str, CRMAlertPayload] = {}

    def create_alert(
        self,
        hcp_profile: Dict[str, Any],
        scoring_result: ScoringResult,
        feature_dict: Dict[str, Any],
    ) -> Optional[CRMAlertPayload]:
        """Assemble an individual CRM alert payload and validate governance."""
        h_id = scoring_result.hcp_id
        recent_crm = int(feature_dict.get("feat_recent_crm_touches", 0))

        # Compute drivers and plain-English summary
        top_drivers = self.explanation_agent.compute_feature_attributions(feature_dict)
        summary = self.explanation_agent.generate_explanation_summary(
            hcp_profile=hcp_profile,
            top_drivers=top_drivers,
            confidence=scoring_result.confidence_level,
        )

        # Determine Next Best Action
        nba = self.nba_agent.determine_action(
            hcp_profile=hcp_profile,
            priority_tier=scoring_result.priority_tier,
            probability=scoring_result.calibrated_probability,
            recent_crm_touches=recent_crm,
        )

        alert_id = f"ALT-{datetime.now(timezone.utc).strftime('%Y%m%d')}-{h_id.replace('-', '')}"
        expires_at = datetime.now(timezone.utc) + timedelta(days=30)

        raw_alert_dict = {
            "alert_id": alert_id,
            "hcp_id": h_id,
            "hcp_name": hcp_profile.get("full_name", "Unknown HCP"),
            "specialty": hcp_profile.get("specialty", "Specialty"),
            "institution": hcp_profile.get("affiliated_institution"),
            "territory_id": hcp_profile.get("territory_id", "TERR-UNKNOWN"),
            "priority_tier": scoring_result.priority_tier.value,
            "candidate_probability_score": scoring_result.calibrated_probability,
            "confidence_level": scoring_result.confidence_level.value,
            "explanation_summary": summary,
            "top_contributing_signals": [d.model_dump() for d in top_drivers],
            "recommended_action": nba.action_description,
            "suggested_materials": nba.suggested_materials,
            "channel": nba.channel.value,
            "review_status": ReviewStatus.PENDING_REP_REVIEW.value,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "expires_at": expires_at.isoformat(),
        }

        # Validate with Governance Guardrail (Zero-PHI & Non-Diagnostic)
        audited_dict = self.governance_guardrail.audit_alert_payload(raw_alert_dict)

        alert_obj = CRMAlertPayload(**audited_dict)
        self.alerts_store[alert_id] = alert_obj
        return alert_obj

    def generate_batch_alerts(
        self,
        hcp_profiles: List[Dict[str, Any]],
        scoring_results: List[ScoringResult],
        features_list: List[Dict[str, Any]],
        target_tiers: Optional[List[PriorityTier]] = None,
    ) -> List[CRMAlertPayload]:
        """Generate alerts for prioritized HCP targets."""
        if target_tiers is None:
            target_tiers = [PriorityTier.HIGH, PriorityTier.MEDIUM]

        hcp_map = {h["hcp_id"]: h for h in hcp_profiles}
        feat_map = {f["hcp_id"]: f for f in features_list}

        generated_alerts = []
        for res in scoring_results:
            if res.priority_tier in target_tiers:
                h_prof = hcp_map.get(res.hcp_id, {})
                f_dict = feat_map.get(res.hcp_id, {})
                alert = self.create_alert(h_prof, res, f_dict)
                if alert:
                    generated_alerts.append(alert)

        logger.info(f"Generated {len(generated_alerts)} compliant CRM alerts.")
        return generated_alerts

    def get_alerts_by_territory(self, territory_id: str) -> List[CRMAlertPayload]:
        """Filter active alerts by territory ID for rep call planning."""
        return [
            a for a in self.alerts_store.values()
            if a.territory_id == territory_id
        ]
