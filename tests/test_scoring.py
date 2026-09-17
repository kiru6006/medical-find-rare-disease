"""Unit tests for CandidateScoringAgent."""

from patient_finding_agent.scoring import CandidateScoringAgent
from patient_finding_agent.schemas import PriorityTier


def test_candidate_scoring_high_probability():
    agent = CandidateScoringAgent(high_threshold=0.75, medium_threshold=0.50)
    high_signal_feat = {
        "hcp_id": "HCP-HIGH-01",
        "feat_symptom_triad_count_36m": 4.0,
        "feat_lvh_with_neuropathy_ratio": 1.0,
        "feat_carpal_tunnel_bilateral_flag": 1.0,
        "feat_coe_referral_velocity": 4.5,
        "feat_refractory_hf_med_rate": 1.0,
        "feat_median_diagnostic_delay_days": 400.0,
        "feat_multispecialist_visit_count": 6.0,
        "feat_unexplained_ed_visit_rate": 0.5,
        "feat_treatment_escalation_count": 3.0,
        "feat_outward_specialist_degree": 5.0,
        "feat_hcp_patient_volume_decile": 8.0,
        "feat_recent_crm_touches": 0.0,
    }

    result = agent.score_hcp(high_signal_feat)
    assert result.calibrated_probability >= 0.75
    assert result.priority_tier == PriorityTier.HIGH


def test_candidate_scoring_low_probability():
    agent = CandidateScoringAgent(high_threshold=0.75, medium_threshold=0.50)
    zero_signal_feat = {
        "hcp_id": "HCP-ZERO-01",
        "feat_symptom_triad_count_36m": 0.0,
        "feat_lvh_with_neuropathy_ratio": 0.0,
        "feat_carpal_tunnel_bilateral_flag": 0.0,
        "feat_coe_referral_velocity": 0.0,
        "feat_refractory_hf_med_rate": 0.0,
        "feat_median_diagnostic_delay_days": 0.0,
        "feat_multispecialist_visit_count": 0.0,
        "feat_unexplained_ed_visit_rate": 0.0,
        "feat_treatment_escalation_count": 0.0,
        "feat_outward_specialist_degree": 1.0,
        "feat_hcp_patient_volume_decile": 2.0,
        "feat_recent_crm_touches": 1.0,
    }

    result = agent.score_hcp(zero_signal_feat)
    assert result.calibrated_probability < 0.25
    assert result.priority_tier == PriorityTier.EXCLUDED
