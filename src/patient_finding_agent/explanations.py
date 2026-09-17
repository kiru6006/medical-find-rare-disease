"""Explanation Agent: Generates plain-English feature attributions and signal summaries."""

import logging
from typing import Dict, List, Any
from patient_finding_agent.schemas import FeatureDriver, ConfidenceLevel
from patient_finding_agent.scoring import FEATURE_WEIGHTS

logger = logging.getLogger("PatientFindingAgent.Explanations")

FEATURE_DESCRIPTIONS = {
    "feat_symptom_triad_count_36m": "High concentration of unexplained cardiac, neuropathic, and musculoskeletal symptoms",
    "feat_lvh_with_neuropathy_ratio": "Co-occurrence of left ventricular hypertrophy and peripheral neuropathy",
    "feat_carpal_tunnel_bilateral_flag": "History of bilateral carpal tunnel release procedures",
    "feat_median_diagnostic_delay_days": "Multi-year diagnostic latency without definitive resolution",
    "feat_multispecialist_visit_count": "Frequent consultations across cardiology and neurology specialists",
    "feat_unexplained_ed_visit_rate": "Recurrent emergency/urgent care visits for unexplained fatigue and dyspnea",
    "feat_refractory_hf_med_rate": "Unresponsive standard heart failure medical therapy regimen",
    "feat_treatment_escalation_count": "Escalating diuretic dosages without symptom improvement",
    "feat_coe_referral_velocity": "Surge in outward patient referrals to regional Center of Excellence",
    "feat_outward_specialist_degree": "Active patient co-management network with local specialists",
    "feat_hcp_patient_volume_decile": "High overall patient caseload in primary specialty",
    "feat_recent_crm_touches": "Recent commercial field interaction history",
}


class ExplanationAgent:
    """Computes feature attributions and formats human-readable explanations."""

    def __init__(self, top_k_signals: int = 3):
        self.top_k_signals = top_k_signals

    def compute_feature_attributions(self, feat_dict: Dict[str, Any]) -> List[FeatureDriver]:
        """Compute linear SHAP attribution proxy for each feature."""
        attributions = []
        for feat_name, weight in FEATURE_WEIGHTS.items():
            val = float(feat_dict.get(feat_name, 0.0))
            attr_val = round(val * weight, 3)
            if attr_val > 0.1:  # Only surface meaningful positive drivers
                attributions.append(
                    FeatureDriver(
                        signal_name=feat_name,
                        signal_description=FEATURE_DESCRIPTIONS.get(feat_name, feat_name),
                        attribution_weight=attr_val,
                    )
                )

        # Sort descending by attribution weight
        attributions.sort(key=lambda d: d.attribution_weight, reverse=True)
        return attributions[: self.top_k_signals]

    def generate_explanation_summary(
        self,
        hcp_profile: Dict[str, Any],
        top_drivers: List[FeatureDriver],
        confidence: ConfidenceLevel,
    ) -> str:
        """Generate a concise, compliant narrative summary for commercial field reps."""
        if not top_drivers:
            return (
                "Prioritized based on general practice specialty alignment and regional candidate density. "
                "Review practice profile before outreach."
            )

        driver_descriptions = [d.signal_description.lower() for d in top_drivers]
        if len(driver_descriptions) == 1:
            signal_text = driver_descriptions[0]
        elif len(driver_descriptions) == 2:
            signal_text = f"{driver_descriptions[0]} alongside {driver_descriptions[1]}"
        else:
            signal_text = f"{driver_descriptions[0]}, co-occurring with {driver_descriptions[1]}, and {driver_descriptions[2]}"

        summary = (
            f"Prioritized due to observable clinical proxy signals: {signal_text}. "
            f"Confidence level is {confidence.value}. Subject to authorized field review."
        )
        return summary
