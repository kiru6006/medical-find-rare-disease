"""Unit tests for CRMAlertAgent and NextBestActionAgent."""

from patient_finding_agent.crm_alerts import CRMAlertAgent
from patient_finding_agent.explanations import ExplanationAgent
from patient_finding_agent.next_best_action import NextBestActionAgent
from patient_finding_agent.governance import GovernanceGuardrail
from patient_finding_agent.schemas import ScoringResult, PriorityTier, ConfidenceLevel, AlertChannel


def test_crm_alert_generation_high_priority():
    gov = GovernanceGuardrail(strict_mode=True)
    exp = ExplanationAgent()
    nba = NextBestActionAgent()
    crm_agent = CRMAlertAgent(explanation_agent=exp, nba_agent=nba, governance_guardrail=gov)

    hcp_profile = {
        "hcp_id": "HCP-8492",
        "full_name": "Dr. Eleanor Vance, MD",
        "specialty": "Cardiology",
        "affiliated_institution": "Metro Health Medical Center",
        "territory_id": "TERR-NE-04",
    }

    scoring_res = ScoringResult(
        hcp_id="HCP-8492",
        raw_score=3.25,
        calibrated_probability=0.892,
        priority_tier=PriorityTier.HIGH,
        confidence_level=ConfidenceLevel.HIGH,
        rank=1,
    )

    feat_dict = {
        "hcp_id": "HCP-8492",
        "feat_symptom_triad_count_36m": 3.0,
        "feat_lvh_with_neuropathy_ratio": 0.8,
        "feat_carpal_tunnel_bilateral_flag": 1.0,
        "feat_recent_crm_touches": 0.0,
    }

    alert = crm_agent.create_alert(hcp_profile, scoring_res, feat_dict)
    assert alert is not None
    assert alert.hcp_id == "HCP-8492"
    assert alert.priority_tier == PriorityTier.HIGH
    assert alert.candidate_probability_score == 0.892
    assert alert.channel == AlertChannel.CRM_PUSH_ALERT
    assert alert.compliance_verified is True
    assert len(alert.top_contributing_signals) > 0


def test_get_alerts_by_territory_filtering():
    gov = GovernanceGuardrail(strict_mode=True)
    exp = ExplanationAgent()
    nba = NextBestActionAgent()
    crm_agent = CRMAlertAgent(explanation_agent=exp, nba_agent=nba, governance_guardrail=gov)

    hcp1 = {"hcp_id": "HCP-1", "full_name": "Dr. One", "territory_id": "TERR-01"}
    hcp2 = {"hcp_id": "HCP-2", "full_name": "Dr. Two", "territory_id": "TERR-02"}

    res1 = ScoringResult(hcp_id="HCP-1", raw_score=2.0, calibrated_probability=0.8, priority_tier=PriorityTier.HIGH, confidence_level=ConfidenceLevel.HIGH)
    res2 = ScoringResult(hcp_id="HCP-2", raw_score=2.0, calibrated_probability=0.8, priority_tier=PriorityTier.HIGH, confidence_level=ConfidenceLevel.HIGH)

    crm_agent.create_alert(hcp1, res1, {"hcp_id": "HCP-1", "feat_symptom_triad_count_36m": 2.0})
    crm_agent.create_alert(hcp2, res2, {"hcp_id": "HCP-2", "feat_symptom_triad_count_36m": 2.0})

    terr1_alerts = crm_agent.get_alerts_by_territory("TERR-01")
    assert len(terr1_alerts) == 1
    assert terr1_alerts[0].hcp_id == "HCP-1"
