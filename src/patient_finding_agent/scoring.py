"""Candidate Scoring Agent: Probabilistic ML inference and probability calibration."""

import math
import logging
from typing import List, Dict, Any, Tuple
from patient_finding_agent.schemas import PriorityTier, ConfidenceLevel, ScoringResult

logger = logging.getLogger("PatientFindingAgent.Scoring")

FEATURE_WEIGHTS = {
    "feat_symptom_triad_count_36m": 2.45,
    "feat_lvh_with_neuropathy_ratio": 1.85,
    "feat_carpal_tunnel_bilateral_flag": 1.20,
    "feat_median_diagnostic_delay_days": 0.0035,
    "feat_multispecialist_visit_count": 0.35,
    "feat_unexplained_ed_visit_rate": 0.85,
    "feat_refractory_hf_med_rate": 1.10,
    "feat_treatment_escalation_count": 0.40,
    "feat_coe_referral_velocity": 1.65,
    "feat_outward_specialist_degree": 0.20,
    "feat_hcp_patient_volume_decile": 0.05,
    "feat_recent_crm_touches": -0.05,
}

BIAS_INTERCEPT = -4.20  # Calibrated for ~4.5% baseline candidate prevalence


def sigmoid(z: float) -> float:
    """Compute numerically stable sigmoid function."""
    if z >= 45.0:
        return 1.0
    elif z <= -45.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-z))


class CandidateScoringAgent:
    """Computes calibrated candidate probability scores and assigns priority tiers."""

    def __init__(
        self,
        high_threshold: float = 0.75,
        medium_threshold: float = 0.50,
        low_threshold: float = 0.25,
    ):
        self.high_threshold = high_threshold
        self.medium_threshold = medium_threshold
        self.low_threshold = low_threshold

    def calculate_raw_logit(self, feat_dict: Dict[str, Any]) -> float:
        """Calculate linear combination logit for an HCP feature vector."""
        z = BIAS_INTERCEPT
        for feat_name, weight in FEATURE_WEIGHTS.items():
            val = float(feat_dict.get(feat_name, 0.0))
            z += val * weight
        return z

    def score_hcp(self, feat_dict: Dict[str, Any]) -> ScoringResult:
        """Score an individual HCP and return a calibrated ScoringResult."""
        h_id = feat_dict["hcp_id"]
        z = self.calculate_raw_logit(feat_dict)
        prob = round(sigmoid(z), 4)

        if prob >= self.high_threshold:
            tier = PriorityTier.HIGH
            conf = ConfidenceLevel.HIGH
        elif prob >= self.medium_threshold:
            tier = PriorityTier.MEDIUM
            conf = ConfidenceLevel.MEDIUM
        elif prob >= self.low_threshold:
            tier = PriorityTier.LOW
            conf = ConfidenceLevel.LOW
        else:
            tier = PriorityTier.EXCLUDED
            conf = ConfidenceLevel.LOW

        return ScoringResult(
            hcp_id=h_id,
            raw_score=round(z, 4),
            calibrated_probability=prob,
            priority_tier=tier,
            confidence_level=conf,
        )

    def score_all_hcps(
        self, feature_rows: List[Dict[str, Any]], max_targets: int = 1200
    ) -> List[ScoringResult]:
        """Score all HCPs, sort by probability descending, and rank targets."""
        logger.info(f"Scoring {len(feature_rows)} HCP feature records...")
        results = [self.score_hcp(row) for row in feature_rows]

        # Sort descending by calibrated probability
        results.sort(key=lambda r: r.calibrated_probability, reverse=True)

        for rank_idx, r in enumerate(results, start=1):
            r.rank = rank_idx

        high_count = sum(1 for r in results if r.priority_tier == PriorityTier.HIGH)
        med_count = sum(1 for r in results if r.priority_tier == PriorityTier.MEDIUM)
        logger.info(
            f"Scoring complete. High Priority: {high_count}, Medium: {med_count}, Total: {len(results)}"
        )
        return results
