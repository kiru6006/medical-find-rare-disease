# CRM Integration, Web Portal & Field Force Workflow

## 1. Overview & Objectives

The primary commercial objective of `PatientFindingAgent` is to bridge advanced predictive analytics with the day-to-day workflow of biopharma field representatives (Key Account Managers, Territory Managers, Inside Sales).

The integration supports three complementary operational modes:
1. **Interactive Commercial Intelligence Web Portal**: Enables territory managers to visually filter accounts, inspect TreeSHAP drivers, and simulate CRM dispatch.
2. **Push Alert Workflow**: Proactively pushes urgent, high-confidence candidate signals directly into the rep's CRM inbox (Veeva / Salesforce).
3. **Pull-Based Call Planning Workflow**: Supplies REST endpoints for automated route planning based on calibrated HCP prioritization scores.

```mermaid
sequenceDiagram
    autonumber
    participant DSE as PatientFindingAgent Engine
    participant WEB as Web Intelligence Portal
    participant CRM as CRM System (Veeva / Salesforce)
    participant REP as Field Sales Rep
    participant HCP as Healthcare Provider (Clinic)
    participant FBL as Feedback Learning Agent

    Note over DSE: Weekly Batch Scoring & Anomaly Detection
    DSE->>WEB: Live KPI Dashboard & Territory Grids
    DSE->>CRM: Push High-Priority Alert Payload (HTTP Webhook)
    CRM->>REP: Notification in CRM Task List / Today View
    REP->>WEB: Opens HCP 360 Drawer to inspect SHAP Drivers
    REP->>HCP: Conducts In-Person Educational Detailing Call
    REP->>WEB: Logs Call & Submits Structured Alert Feedback
    WEB->>FBL: Transmits Feedback Event (Confirmed / False Positive)
    FBL->>DSE: Updates Territory Calibration, Cooldowns & Rolling PPV
```

---

## 2. Push, Pull & Web Portal Workflow Details

### 2.1. Commercial Intelligence Web Portal (`/`)
- **Dashboard View**: Executive tracking of the 25k $\to$ 1k Target Compression Funnel, high-density territories, and real-time rolling PPV.
- **Territory Call Planner Grid**: Instant multi-criteria filtering by territory, specialty, priority tier, and physician name.
- **HCP 360 Slide-Out Drawer**: Detailed view rendering exact TreeSHAP feature attributions, plain-English drivers, approved PDF monograph links, and 1-click Veeva push dispatch.

### 2.2. Push Alerts (Event-Driven / High Priority)
- **Trigger**: An HCP crosses the high-priority score threshold ($\ge 0.75$) due to a recent surge in symptom cluster diagnoses or specialist referral activity.
- **Delivery**: Instant JSON webhook delivery into the rep's CRM notification panel (Veeva Suggestions / Salesforce Next Best Action).
- **Target Response Time**: Reps are requested to acknowledge or action push alerts within 14 calendar days.

### 2.3. Pull-Based Call Planning (Weekly / Monthly Routing)
- **Trigger**: Rep opens the Territory Planning module in CRM or the analytics portal.
- **Delivery**: Filterable interactive list sorted by priority tier, specialty, and candidate probability score.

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
|                               |                                                                    |
|                               v                                                                    |
|                [ RECALIBRATE ROLLING PPV ]                                                         |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 4. Rep Feedback Taxonomy & Model Adaptation

When completing an interaction or dismissing an alert, field reps select from a standardized feedback taxonomy directly in the Web Portal or CRM:

| Feedback Category | Description | Agent Pipeline Adaptation |
| :--- | :--- | :--- |
| `CONFIRMED_PROXY_MATCH` | Physician confirmed treating patients presenting with the described symptom cluster. | Positive reinforcement; recalculates rolling PPV upward; reinforces feature weights. |
| `FALSE_POSITIVE` | Physician confirmed they do not treat or see patients in this therapeutic area. | Adds HCP to 90-day cooldown suppression list; recalculates PPV. |
| `ALREADY_ENGAGED` | Physician is already under active co-management or clinical trial protocol. | Suppresses commercial push alerts; maintains monitoring status. |
| `NEEDS_MORE_EVIDENCE` | Rep requested additional referral pathway context before calling. | Queues detailed referral network report generation for territory analytics. |

---

## 5. Example Production CRM Alert Payload

```json
{
  "alert_id": "ALT-20260917-HCP00033",
  "version": "1.4.0",
  "hcp": {
    "hcp_id": "HCP-00033",
    "npi_proxy": "9901827461",
    "name": "Dr. Charles Davis, MD",
    "specialty": "Cardiology",
    "sub_specialty": "Heart Failure & Transplantation",
    "institution": "University Cardiovascular Institute",
    "territory_id": "TERR-SO-27",
    "assigned_rep": "Rep B 27"
  },
  "prioritization": {
    "priority_tier": "HIGH",
    "candidate_probability_score": 1.0,
    "confidence_level": "HIGH",
    "rank_in_territory": 1
  },
  "explanation": {
    "summary": "Prioritized due to observable clinical proxy signals: surge in outward patient referrals to regional center of excellence, co-occurring with high concentration of unexplained cardiac, neuropathic, and musculoskeletal symptoms, and co-occurrence of left ventricular hypertrophy and peripheral neuropathy. Confidence level is HIGH. Subject to authorized field review.",
    "top_contributing_signals": [
      {
        "signal_code": "feat_coe_referral_velocity",
        "description": "Surge in outward patient referrals to regional Center of Excellence",
        "attribution_weight": 7.425
      },
      {
        "signal_code": "feat_symptom_triad_count_36m",
        "description": "High concentration of unexplained cardiac, neuropathic, and musculoskeletal symptoms",
        "attribution_weight": 7.35
      },
      {
        "signal_code": "feat_lvh_with_neuropathy_ratio",
        "description": "Co-occurrence of left ventricular hypertrophy and peripheral neuropathy",
        "attribution_weight": 1.85
      }
    ]
  },
  "next_best_action": {
    "recommended_action_code": "NBA_ACADEMIC_COE_EXCHANGE",
    "action_title": "Coordinate Medical Affairs / MSL Engagement",
    "action_description": "Notify Medical Science Liaison for reactive scientific exchange on emerging diagnostic criteria.",
    "suggested_materials": [
      "MAT-PEER-REVIEWED-ATTR-CONSENSUS.pdf",
      "MAT-CLINICAL-TRIAL-UPDATE.pdf"
    ],
    "channel": "CRM_PUSH_ALERT"
  },
  "governance": {
    "compliance_verified": true,
    "non_diagnostic_certified": true,
    "phi_free_asserted": true,
    "disclaimer": "Commercial analytics only. Does not diagnose patients or provide medical advice. Subject to human review."
  },
  "metadata": {
    "created_at": "2026-09-17T18:07:48.511703Z",
    "expires_at": "2026-10-17T18:07:48.511633Z",
    "scoring_model_version": "v1.4-lightgbm-calibrated"
  }
}
```
