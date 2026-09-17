# CRM Integration & Field Force Workflow

## 1. Overview & Objectives

The primary commercial objective of `PatientFindingAgent` is to bridge advanced predictive analytics with the day-to-day workflow of biopharma field representatives (Key Account Managers, Territory Managers, Inside Sales).

The integration supports two complementary operational modes:
1. **Push Alert Workflow**: Proactively pushes urgent, high-confidence candidate signals directly into the rep's CRM inbox.
2. **Pull-Based Call Planning Workflow**: Enables reps to dynamically filter and plan weekly geographic routing based on calibrated HCP prioritization scores.

```mermaid
sequenceDiagram
    autonumber
    participant DSE as PatientFindingAgent Engine
    participant CRM as CRM System (Veeva / Salesforce)
    participant REP as Field Sales Rep
    participant HCP as Healthcare Provider (Clinic)
    participant FBL as Feedback Learning Agent

    Note over DSE: Weekly Batch Scoring & Anomaly Detection
    DSE->>CRM: Push High-Priority Alert Payload (HTTP Webhook)
    CRM->>REP: Notification in CRM Task List / Today View
    REP->>CRM: Reviews Alert Rationale & Top Drivers (SHAP)
    REP->>HCP: Conducts In-Person Educational Detailing Call
    REP->>CRM: Logs Call & Submits Structured Alert Feedback
    CRM->>FBL: Transmits Feedback Event (Confirmed / False Positive)
    FBL->>DSE: Updates Territory Calibration & Suppression Rules
```

---

## 2. Push vs. Pull Workflow Details

### 2.1. Push Alerts (Event-Driven / High Priority)
- **Trigger**: An HCP crosses the high-priority score threshold ($\ge 0.75$) due to a recent surge in symptom cluster diagnoses or specialist referral activity.
- **Delivery**: Instant JSON webhook delivery into the rep's CRM notification panel (Veeva Suggestions / Salesforce Next Best Action).
- **Target Response Time**: Reps are requested to acknowledge or action push alerts within 14 calendar days.

### 2.2. Pull-Based Call Planning (Weekly / Monthly Routing)
- **Trigger**: Rep opens the Territory Planning module in CRM or the analytics portal.
- **Delivery**: Filterable interactive list sorted by:
  - Priority Tier (`HIGH`, `MEDIUM`, `LOW`)
  - Sub-Specialty (e.g., Heart Failure, Neuropathy, Geneticists)
  - Geographic Proximity / Zip3 cluster
  - Days Since Last Detailing Interaction

---

## 3. Alert State Lifecycle

```
+----------------------------------------------------------------------------------------------------+
|                                      Alert State Lifecycle Machine                                 |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|   [ GENERATED ]  ---> [ PENDING_REP_REVIEW ]                                                       |
|                               |                                                                    |
|           +-------------------+-------------------+-------------------+                            |
|           |                                       |                   |                            |
|           v                                       v                   v                            |
|      [ ACCEPTED ]                            [ DISMISSED ]       [ EXPIRED ]                       |
|           |                                       |             (Auto after 30d)                   |
|           v                                       v                                                |
|   [ DETAIL_LOGGED ]                      [ REASON_RECORDED ]                                       |
|           |                                       |                                                |
|           +-------------------+-------------------+                                                |
|                               |                                                                    |
|                               v                                                                    |
|                     [ FEEDBACK_SUBMITTED ]                                                         |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

1. **GENERATED**: Created by `CRMAlertAgent` and validated by `GovernanceGuardrail`.
2. **PENDING_REP_REVIEW**: Visible in the rep's CRM queue.
3. **ACCEPTED**: Rep schedules a call or adds HCP to immediate weekly routing.
4. **DISMISSED**: Rep rejects alert; system prompts for dismissal reason.
5. **DETAIL_LOGGED**: In-person or digital interaction completed.
6. **FEEDBACK_SUBMITTED**: Ground truth proxy feedback transmitted back to `FeedbackLearningAgent`.

---

## 4. Rep Feedback Taxonomy & Model Adaptation

When completing an interaction or dismissing an alert, field reps select from a standardized feedback taxonomy:

| Feedback Category | Description | Agent Pipeline Adaptation |
| :--- | :--- | :--- |
| `CONFIRMED_PROXY_MATCH` | Physician confirmed treating patients presenting with the described symptom cluster. | Positive reinforcement; reinforces feature weights for related specialty profiles. |
| `FALSE_POSITIVE` | Physician confirmed they do not treat or see patients in this therapeutic area. | Adds HCP to 90-day cooldown suppression list; updates false-positive penalty weights. |
| `ALREADY_ENGAGED` | Physician is already under active co-management or clinical trial protocol. | Suppresses commercial push alerts; maintains monitoring status. |
| `NEEDS_MORE_EVIDENCE` | Rep requested additional referral pathway context before calling. | Queues detailed referral network report generation for territory analytics. |

---

## 5. Example Production CRM Alert Payload (Veeva / Salesforce)

```json
{
  "alert_id": "ALT-20260918-HCP8492",
  "version": "1.2.0",
  "hcp": {
    "hcp_id": "HCP-8492",
    "npi_proxy": "9901827461",
    "name": "Dr. Eleanor Vance, MD",
    "specialty": "Cardiology",
    "sub_specialty": "Heart Failure & Transplantation",
    "institution": "Metro Health Medical Center",
    "territory_id": "TERR-NE-04",
    "assigned_rep": "Alex Taylor"
  },
  "prioritization": {
    "priority_tier": "HIGH",
    "candidate_probability_score": 0.892,
    "confidence_level": "HIGH",
    "rank_in_territory": 1
  },
  "explanation": {
    "summary": "High concentration of unexplained left ventricular hypertrophy (LVH) co-occurring with peripheral neuropathy and carpal tunnel release history within the past 18 months. Referral velocity to regional Amyloidosis Center has increased 3x.",
    "top_contributing_signals": [
      {
        "signal_code": "SIG_LVH_NEUROPATHY_CLUSTER",
        "description": "Unexplained LVH co-occurring with peripheral neuropathy",
        "attribution_weight": 0.38
      },
      {
        "signal_code": "SIG_DIAGNOSTIC_DELAY_24M",
        "description": "Multi-specialist diagnostic latency exceeding 24 months",
        "attribution_weight": 0.27
      },
      {
        "signal_code": "SIG_REFRACTORY_HF_TREATMENT",
        "description": "Unresponsive standard heart failure medical therapy",
        "attribution_weight": 0.21
      }
    ]
  },
  "next_best_action": {
    "recommended_action_code": "NBA_DETAIL_DIFFERENTIAL_DX",
    "action_title": "Schedule In-Person Educational Detailing",
    "action_description": "Schedule in-person educational detailing on differential diagnosis markers; provide disease awareness monograph.",
    "suggested_materials": ["MAT-ATTR-DIFF-DX-2026.pdf", "MAT-TESTING-LOCATOR-CARD.pdf"],
    "channel": "CRM_PUSH_ALERT"
  },
  "governance": {
    "compliance_verified": true,
    "non_diagnostic_certified": true,
    "phi_free_asserted": true,
    "disclaimer": "Commercial analytics only. Does not diagnose patients or provide medical advice. Subject to human review."
  },
  "metadata": {
    "created_at": "2026-09-18T09:30:00Z",
    "expires_at": "2026-10-18T09:30:00Z",
    "scoring_model_version": "v1.4-lightgbm-calibrated"
  }
}
```
