# Rare Disease Patient Finding AI Agent (`rare-disease-patient-finding-agent`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Compliance](https://img.shields.io/badge/Governance-Non--Diagnostic%20%7C%20De--Identified-orange.svg)]()

> **An AI/ML-driven commercial analytics and field force orchestration agent for rare disease therapeutics**, inspired by the [Trinity Life Sciences Case Study](https://trinitylifesciences.com/resources/improving-targeting-precision-and-field-force-direction-through-aiml-based-patient-finding/) on improving targeting precision and field direction through AIML-based patient finding.

---

## 🎯 Executive Summary & Mission

Identifying diagnosed or clinically eligible patients with rare diseases is one of the most critical challenges in biopharma commercialization. With traditional broad-scale deciling, commercial field teams are forced to target over **25,000+ Healthcare Providers (HCPs)** with low hit rates, high rep fatigue, and delayed patient access to life-transforming therapies.

`PatientFindingAgent` transforms this paradigm by:
1. Ingesting de-identified/synthetic longitudinal patient journey events, diagnostic clusters, specialist referral pathways, and CRM history.
2. Learning complex diagnostic patterns from historical on-therapy/on-label patient cohorts.
3. Scoring and prioritizing HCPs who have a high likelihood of managing clinically eligible treatment candidates.
4. **Narrows HCP universe from 25,000+ HCPs down to ~1,000 high-priority targets** with explainable drivers.
5. Delivering **push alerts** and **pull-based call planning** into field CRMs (e.g., Veeva, Salesforce Health Cloud) with recommended **Next Best Actions (NBA)**.
6. Closing the loop with field feedback to continuously calibrate prioritization models under strict **Responsible AI & Non-Diagnostic compliance boundaries**.

```
+----------------------------------------------------------------------------------------------------+
|                                    PatientFindingAgent Pipeline                                    |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ Longitudinal Claims / EMR Data ]  --> [ Data Intake Agent ]                                      |
|  [ Specialist Referral Networks   ]  --> [ Feature Engineering Agent ] (Temporal & Graph Features) |
|  [ CRM & Rep Activity History     ]  --> [ Candidate Scoring Agent ] (Calibrated LightGBM/XGBoost) |
|                                                                                                    |
|                                                     |                                              |
|                                                     v                                              |
|                                       [ Explanation Agent (SHAP) ]                                 |
|                                                     |                                              |
|                                                     v                                              |
|                                       [ Next Best Action Agent ]                                   |
|                                                     |                                              |
|                                                     v                                              |
|                                  [ Governance & Compliance Guardrails ]                            |
|                                                     |                                              |
|                                                     v                                              |
|                                   [ CRM Push / Pull Alert Dispatcher ]                             |
|                                                     |                                              |
|                                                     v                                              |
|                 +-----------------------------------+-----------------------------------+          |
|                 |                                                                       |          |
|                 v                                                                       v          |
|     [ Push Alerts to CRM (Veeva) ]                                         [ Rep Pull Call Planning ]|
|                 |                                                                       |          |
|                 +-----------------------------------+-----------------------------------+          |
|                                                     |                                              |
|                                                     v                                              |
|                                      [ Rep Feedback Learning Agent ]                               |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## ⚠️ Important Boundary & Non-Diagnostic Disclaimer

> ### **NON-DIAGNOSTIC / COMMERCIAL ANALYTICS USE ONLY**
>
> - **What this agent DOES NOT do:**
>   - This agent **DOES NOT diagnose individual patients**.
>   - This agent **DOES NOT provide medical advice**, clinical triage, or treatment recommendations.
>   - This agent **DOES NOT ingest, store, or display Protected Health Information (PHI)** or patient identifiable data.
>
> - **What this agent DOES do:**
>   - Generates **macro-level HCP prioritization indices** and commercial signals.
>   - Supports life sciences commercial operations, field sales rep call planning, and medical education targeting using **de-identified or synthetic data**.
>   - All alerts require human-in-the-loop review by authorized commercial field or medical teams before any outreach is initiated.

---

## 🔬 Core Capabilities

| Sub-Agent Component | Core Responsibility |
| :--- | :--- |
| **1. Data Intake Agent** | Validates, standardizes, and ingests longitudinal claims, lab proxies, referral links, and CRM history. |
| **2. Feature Engineering Agent** | Computes symptom proxy density, diagnostic delay vectors, specialist proximity, and time-to-treatment features. |
| **3. Candidate Scoring Agent** | Trains and applies calibrated probabilistic models (LightGBM/XGBoost) to rank HCPs on candidate likelihood. |
| **4. Explanation Agent** | Generates SHAP-based plain-English signal summaries and confidence tiers for field reps. |
| **5. Next Best Action Agent** | Determines compliant field interventions (e.g., educational detailing, medical science liaison routing, digital touchpoints). |
| **6. CRM Alert Agent** | Formats and dispatches structured JSON payloads for CRM webhooks (Push) and territory-level filtering (Pull). |
| **7. Feedback Learning Agent** | Collects rep validation feedback (*Confirmed Proxy Match*, *False Positive*, *Prior Touchpoint*) to adjust calibration. |
| **8. Governance Guardrail** | Enforces zero-PHI assertion, non-diagnostic phrasing checks, and audit logging before alert release. |

---

## 🚀 Quickstart Guide

### 1. Prerequisites & Environment Setup

```bash
# Clone the repository
git clone https://github.com/your-org/rare-disease-patient-finding-agent.git
cd rare-disease-patient-finding-agent

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e .
```

### 2. Generate Synthetic Datasets

Generate a high-fidelity synthetic benchmark dataset of 25,000 HCPs and longitudinal patient journey events:

```bash
python data/generate_synthetic_data.py
```

### 3. Run the End-to-End Pipeline Demo

Execute the full patient-finding pipeline, scoring HCPs, validating compliance, and producing sample CRM alerts:

```bash
python -m patient_finding_agent.main --demo
```

### 4. Launch the FastAPI Service

Start the interactive REST API service for CRM webhooks and call planning:

```bash
uvicorn patient_finding_agent.main:app --host 0.0.0.0 --port 8000 --reload
```
Navigate to `http://localhost:8000/docs` to explore the OpenAPI Swagger documentation.

### 5. Run Automated Tests

```bash
pytest tests/ -v
```

---

## 📊 Example CRM Alert Output

Below is an example of an explainable alert dispatched into the field CRM:

```json
{
  "alert_id": "ALT-20260918-HCP8492",
  "hcp_id": "HCP-8492",
  "hcp_name": "Dr. Eleanor Vance, MD",
  "specialty": "Cardiology / Heart Failure",
  "territory_id": "TERR-NE-04",
  "priority_tier": "HIGH",
  "candidate_probability_score": 0.892,
  "confidence_level": "HIGH",
  "explanation_summary": "High concentration of unexplained left ventricular hypertrophy (LVH) co-occurring with peripheral neuropathy and carpal tunnel release history within the past 18 months. Referral velocity to regional Amyloidosis Center has increased 3x.",
  "top_contributing_signals": [
    {"signal_name": "LVH_with_Neuropathy_Cluster", "attribution_weight": 0.38},
    {"signal_name": "Diagnostic_Delay_Exceeding_24M", "attribution_weight": 0.27},
    {"signal_name": "Unresponsive_Standard_HF_Regimen", "attribution_weight": 0.21}
  ],
  "recommended_action": "Schedule in-person educational detailing on differential diagnosis markers; provide disease awareness monograph.",
  "channel": "CRM_PUSH_ALERT",
  "review_status": "PENDING_REP_REVIEW",
  "compliance_verified": true,
  "created_at": "2026-09-18T09:30:00Z"
}
```

---

## 📁 Repository Structure

```text
rare-disease-patient-finding-agent/
├── README.md                                 # Project overview & quickstart
├── pyproject.toml                            # Dependencies and build configuration
├── configs/
│   ├── model_config.yaml                     # ML hyperparameters, features, thresholds
│   ├── alert_rules.yaml                      # Priority tiers, NBA rules, routing
│   └── compliance_rules.yaml                 # Non-diagnostic guardrails & terms blacklist
├── docs/
│   ├── business_case.md                      # Commercial friction & Trinity case study mapping
│   ├── product_requirements.md               # User personas, PRD, acceptance criteria
│   ├── agent_architecture.md                 # 7-Agent micro-agent design & Mermaid diagrams
│   ├── data_model.md                         # Synthetic schema definitions & data dictionaries
│   ├── ml_approach.md                        # Model formulations, PR-AUC, calibration, SHAP
│   ├── responsible_ai_and_compliance.md      # Non-diagnostic guardrails, HIPAA safe harbor
│   ├── crm_workflow.md                       # Veeva/Salesforce Push & Pull workflows
│   ├── evaluation_plan.md                    # Offline backtesting, A/B pilots, KPIs
│   ├── implementation_plan.md                # 8-week MVP timeline & team structure
│   ├── interview_talking_points.md           # Executive & technical interview scripts
│   └── demo_script.md                        # Step-by-step interactive demo script
├── src/
│   └── patient_finding_agent/
│       ├── __init__.py                       # Package exports
│       ├── main.py                           # FastAPI application & CLI entrypoints
│       ├── config.py                         # Settings & YAML config loader
│       ├── schemas.py                        # Pydantic data models & payload contracts
│       ├── data_intake.py                    # DataIntakeAgent: ingestion & validation
│       ├── feature_engineering.py            # FeatureEngineeringAgent: temporal & graph features
│       ├── scoring.py                        # CandidateScoringAgent: calibrated ML models
│       ├── explanations.py                   # ExplanationAgent: SHAP & plain-English drivers
│       ├── next_best_action.py               # NextBestActionAgent: rule & policy engine
│       ├── crm_alerts.py                     # CRMAlertAgent: push/pull dispatching
│       ├── feedback.py                       # FeedbackLearningAgent: loop calibration
│       └── governance.py                     # GovernanceGuardrail: non-diagnostic & zero-PHI audit
├── data/
│   ├── synthetic/                            # De-identified CSV files
│   └── generate_synthetic_data.py            # Synthetic journey & HCP data generator
├── notebooks/
│   ├── 01_exploratory_analysis.ipynb         # Interactive dataset inspection
│   └── 02_model_training.ipynb               # Baseline model training & calibration
├── tests/
│   ├── __init__.py
│   ├── test_schemas.py                       # Schema contract tests
│   ├── test_feature_engineering.py           # Feature logic tests
│   ├── test_scoring.py                       # Scoring & calibration tests
│   ├── test_crm_alerts.py                    # Alert payload tests
│   └── test_governance.py                    # Compliance & zero-PHI assertion tests
└── docker/
    ├── Dockerfile                            # Production container image
    └── docker-compose.yml                    # Multi-container local orchestration
```

---

## 📚 Detailed Documentation Index

For in-depth architectural, technical, and operational specifications, review the complete documentation suite in `docs/`:

1. [Business Case & Trinity Study Alignment](docs/business_case.md)
2. [Product Requirements Document (PRD)](docs/product_requirements.md)
3. [Agent Architecture & System Design](docs/agent_architecture.md)
4. [Data Model & Synthetic Schema Dictionary](docs/data_model.md)
5. [ML Approach, Calibration & Explainability](docs/ml_approach.md)
6. [Responsible AI & Compliance Framework](docs/responsible_ai_and_compliance.md)
7. [CRM Workflow & Next Best Action Integration](docs/crm_workflow.md)
8. [Evaluation Plan & Field Pilot Framework](docs/evaluation_plan.md)
9. [8-Week Implementation & Delivery Plan](docs/implementation_plan.md)
10. [Executive & Technical Interview Talking Points](docs/interview_talking_points.md)
11. [Interactive Demo Script](docs/demo_script.md)

---

## 🛡️ License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
