"""Unit tests for Pydantic domain schemas."""

from datetime import date, datetime
import pytest
from patient_finding_agent.schemas import (
    HCPProfileSchema,
    PatientProfileSchema,
    PriorityTier,
    ConfidenceLevel,
    AlertChannel,
    CRMAlertPayload,
    FeatureDriver,
    FeedbackSubmission,
    FeedbackOutcomeCategory,
)


def test_hcp_profile_schema_validation():
    hcp = HCPProfileSchema(
        hcp_id="HCP-0001",
        full_name="Dr. Eleanor Vance, MD",
        specialty="Cardiology",
        sub_specialty="Heart Failure",
        affiliated_institution="Metro Health",
        territory_id="TERR-NE-01",
        historical_rx_decile=5,
        address_state="MA",
        address_zip3="021",
        is_active_target=True,
    )
    assert hcp.hcp_id == "HCP-0001"
    assert hcp.historical_rx_decile == 5


def test_crm_alert_payload_validation():
    alert = CRMAlertPayload(
        alert_id="ALT-20260918-0001",
        hcp_id="HCP-0001",
        hcp_name="Dr. Eleanor Vance, MD",
        specialty="Cardiology",
        territory_id="TERR-NE-01",
        priority_tier=PriorityTier.HIGH,
        candidate_probability_score=0.885,
        confidence_level=ConfidenceLevel.HIGH,
        explanation_summary="High concentration of unexplained LVH co-occurring with peripheral neuropathy.",
        top_contributing_signals=[
            FeatureDriver(
                signal_name="feat_symptom_triad_count_36m",
                signal_description="Symptom Triad",
                attribution_weight=0.45,
            )
        ],
        recommended_action="Schedule in-person educational detailing.",
        suggested_materials=["MAT-ATTR-DIFF-DX-2026.pdf"],
        channel=AlertChannel.CRM_PUSH_ALERT,
    )
    assert alert.priority_tier == PriorityTier.HIGH
    assert alert.candidate_probability_score == 0.885


def test_feedback_submission_validation():
    fbd = FeedbackSubmission(
        alert_id="ALT-001",
        hcp_id="HCP-0001",
        rep_id="REP-101",
        outcome_category=FeedbackOutcomeCategory.CONFIRMED_PROXY_MATCH,
        notes="Physician confirmed candidate patients under active workup.",
    )
    assert fbd.outcome_category == FeedbackOutcomeCategory.CONFIRMED_PROXY_MATCH
    assert fbd.rep_id == "REP-101"
