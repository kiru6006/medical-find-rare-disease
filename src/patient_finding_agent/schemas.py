"""Pydantic schemas and data contracts for PatientFindingAgent."""

from datetime import date, datetime, timezone
from enum import Enum
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field, field_validator


class PriorityTier(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    MONITOR = "MONITOR"
    EXCLUDED = "EXCLUDED"


class ConfidenceLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"
    EMERGING = "EMERGING"


class AlertChannel(str, Enum):
    CRM_PUSH_ALERT = "CRM_PUSH_ALERT"
    CALL_PLAN_PULL = "CALL_PLAN_PULL"
    INSIDE_SALES = "INSIDE_SALES"


class ReviewStatus(str, Enum):
    PENDING_REP_REVIEW = "PENDING_REP_REVIEW"
    ACCEPTED = "ACCEPTED"
    DISMISSED = "DISMISSED"
    DETAIL_LOGGED = "DETAIL_LOGGED"
    EXPIRED = "EXPIRED"


class FeedbackOutcomeCategory(str, Enum):
    CONFIRMED_PROXY_MATCH = "CONFIRMED_PROXY_MATCH"
    FALSE_POSITIVE = "FALSE_POSITIVE"
    NEEDS_MORE_EVIDENCE = "NEEDS_MORE_EVIDENCE"
    NOT_RELEVANT = "NOT_RELEVANT"
    ALREADY_ENGAGED = "ALREADY_ENGAGED"


# -------------------------------------------------------------------------
# Core Domain Entities
# -------------------------------------------------------------------------

class PatientEventSchema(BaseModel):
    event_id: str
    patient_synthetic_id: str
    hcp_id: str
    event_type: str
    code_system: str
    code_value: str
    code_description: str
    event_date: date
    days_from_index: Optional[int] = None


class PatientProfileSchema(BaseModel):
    patient_synthetic_id: str
    age_bracket: str
    gender_proxy: str
    state_proxy: str
    is_on_therapy_proxy: bool = False
    first_symptom_date: Optional[date] = None


class HCPProfileSchema(BaseModel):
    hcp_id: str
    full_name: str
    specialty: str
    sub_specialty: Optional[str] = None
    affiliated_institution: Optional[str] = None
    territory_id: str
    historical_rx_decile: Optional[int] = Field(default=None, ge=1, le=10)
    address_state: str
    address_zip3: str
    is_active_target: bool = True


class TerritorySchema(BaseModel):
    territory_id: str
    territory_name: str
    region: str
    assigned_rep_id: str
    assigned_rep_name: str


class CRMActivitySchema(BaseModel):
    activity_id: str
    hcp_id: str
    rep_id: str
    territory_id: str
    interaction_type: str
    detail_topic: Optional[str] = None
    interaction_date: date
    rep_sentiment: Optional[str] = None


# -------------------------------------------------------------------------
# Feature & Scoring Payloads
# -------------------------------------------------------------------------

class HCPFeatureVector(BaseModel):
    hcp_id: str
    feat_symptom_triad_count_36m: float
    feat_lvh_with_neuropathy_ratio: float
    feat_carpal_tunnel_bilateral_flag: float
    feat_median_diagnostic_delay_days: float
    feat_multispecialist_visit_count: float
    feat_unexplained_ed_visit_rate: float
    feat_refractory_hf_med_rate: float
    feat_treatment_escalation_count: float
    feat_coe_referral_velocity: float
    feat_outward_specialist_degree: float
    feat_hcp_patient_volume_decile: float
    feat_recent_crm_touches: float


class ScoringResult(BaseModel):
    hcp_id: str
    raw_score: float
    calibrated_probability: float = Field(ge=0.0, le=1.0)
    priority_tier: PriorityTier
    confidence_level: ConfidenceLevel
    rank: Optional[int] = None


class FeatureDriver(BaseModel):
    signal_name: str
    signal_description: str
    attribution_weight: float


# -------------------------------------------------------------------------
# Next Best Action & CRM Alert Payloads
# -------------------------------------------------------------------------

class NextBestAction(BaseModel):
    action_code: str
    action_title: str
    action_description: str
    suggested_materials: List[str] = []
    channel: AlertChannel


class CRMAlertPayload(BaseModel):
    alert_id: str
    hcp_id: str
    hcp_name: str
    specialty: str
    institution: Optional[str] = None
    territory_id: str
    priority_tier: PriorityTier
    candidate_probability_score: float
    confidence_level: ConfidenceLevel
    explanation_summary: str
    top_contributing_signals: List[FeatureDriver]
    recommended_action: str
    suggested_materials: List[str] = []
    channel: AlertChannel
    review_status: ReviewStatus = ReviewStatus.PENDING_REP_REVIEW
    compliance_verified: bool = True
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    expires_at: Optional[datetime] = None


class FeedbackSubmission(BaseModel):
    feedback_id: Optional[str] = None
    alert_id: str
    hcp_id: str
    rep_id: str
    outcome_category: FeedbackOutcomeCategory
    notes: Optional[str] = None
    submitted_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# -------------------------------------------------------------------------
# Pipeline Request / Response
# -------------------------------------------------------------------------

class PipelineRunRequest(BaseModel):
    indication: str = "ATTR-CM"
    max_targets: int = 1200
    force_recalculate: bool = False


class PipelineRunResponse(BaseModel):
    run_id: str
    status: str
    total_hcps_ingested: int
    total_candidate_signals_detected: int
    high_priority_targets_identified: int
    alerts_generated: int
    compliance_passed: bool
    execution_time_seconds: float
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
