# Rare Disease Patient Finding AI Agent (`rare-disease-patient-finding-agent`)

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.110+-green.svg)](https://fastapi.tiangolo.com/)
[![Pydantic v2](https://img.shields.io/badge/Pydantic-v2-e92063.svg)](https://docs.pydantic.dev/)
[![LightGBM](https://img.shields.io/badge/LightGBM-4.7.0-brightgreen.svg)](https://lightgbm.readthedocs.io/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.9+-orange.svg)](https://scikit-learn.org/)
[![UI: Web Portal](https://img.shields.io/badge/UI-Commercial%20Intelligence%20Portal-00d2ff.svg)]()
[![Compliance](https://img.shields.io/badge/Governance-Non--Diagnostic%20%7C%20Zero--PHI-10b981.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **An enterprise-grade AI/ML commercial analytics and field force orchestration agent for rare disease therapeutics**, inspired by the [Trinity Life Sciences Case Study](https://trinitylifesciences.com/resources/improving-targeting-precision-and-field-force-direction-through-aiml-based-patient-finding/) on improving targeting precision and field direction through AIML-based patient finding.

**GitHub Repository**: [https://github.com/kiru6006/rare-disease-patient-finding-agent](https://github.com/kiru6006/rare-disease-patient-finding-agent)

---

## 🎯 Executive Summary & Mission

Identifying diagnosed or clinically eligible patients with rare diseases is one of the most critical challenges in biopharma commercialization. With traditional broad-scale volume deciling, commercial field teams are forced to target over **25,000+ Healthcare Providers (HCPs)** with low hit rates, high rep fatigue, and delayed patient access to life-transforming therapies.

`PatientFindingAgent` transforms this paradigm by:
1. Ingesting de-identified/synthetic longitudinal patient journey events, diagnostic clusters, specialist referral pathways, and CRM history.
2. Learning complex diagnostic patterns from historical on-therapy/on-label patient cohorts.
3. Scoring and prioritizing HCPs who have a high likelihood of managing clinically eligible treatment candidates.
4. **Narrowing the HCP universe from 25,000+ HCPs down to ~1,000 high-priority targets** with explainable drivers.
5. Delivering **push alerts** and **pull-based call planning** through an **Interactive Web Intelligence Portal** and CRM webhooks (Veeva / Salesforce) with recommended **Next Best Actions (NBA)**.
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
|                                       [ Explanation Agent (TreeSHAP) ]                             |
|                                                     |                                              |
|                                                     v                                              |
|                                       [ Next Best Action Agent ]                                   |
|                                                     |                                              |
|                                                     v                                              |
|                                  [ Governance & Compliance Guardrails ]                            |
|                                                     |                                              |
|                                                     v                                              |
|                 +-----------------------------------+-----------------------------------+          |
|                 |                                                                       |          |
|                 v                                                                       v          |
|     [ Push Alerts to CRM (Veeva) ]                             [ Web Portal & Call Planning (Pull) ]|
|                 |                                                                       |          |
|                 +-----------------------------------+-----------------------------------+          |
|                                                     |                                              |
|                                                     v                                              |
|                                      [ Rep Feedback Learning Agent ]                               |
|                                                     |                                              |
|                                                     v                                              |
|                                    [ Rolling Field PPV Recalculation ]                             |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 📸 Visual Use Case Gallery

For full-resolution previews and deep-dive clinical workflow explanations, see the dedicated [**docs/SCREENSHOTS.md**](docs/SCREENSHOTS.md) gallery.

| Use Case | Description | Visual Preview |
| :--- | :--- | :--- |
| **UC-01: Executive Portfolio Intelligence** | Macro commercial KPI dashboard with dynamic Target Compression Funnel (25,480 &rarr; 1,020 &rarr; 420 HCPs). | [![UC-01](docs/screenshots/uc01_executive_dashboard.png)](docs/SCREENSHOTS.md#uc-01-executive-portfolio-intelligence--target-funnel) |
| **UC-02: Territory Call Planner** | Interactive territory filtering (`TERR-NE-01`, `TERR-SO-27`), multi-attribute prioritization, and candidate scores. | [![UC-02](docs/screenshots/uc02_territory_call_planner.png)](docs/SCREENSHOTS.md#uc-02-territory-call-planner--multi-attribute-hcp-prioritization) |
| **UC-03: HCP 360 & TreeSHAP Drivers** | Slide-out drawer with calibrated probability gauge, signal weights, and clinical proxy feature contributions. | [![UC-03](docs/screenshots/uc03_hcp_360_shap_waterfall.png)](docs/SCREENSHOTS.md#uc-03-hcp-360--treeshap-feature-attribution-waterfall) |
| **UC-04: Next Best Action & CRM Push** | Compliant scientific detailing recommendations, MLR-approved collateral links, and Veeva CRM dispatch. | [![UC-04](docs/screenshots/uc04_next_best_action_crm_push.png)](docs/SCREENSHOTS.md#uc-04-next-best-action-nba-engine--veeva-crm-dispatch) |
| **UC-05: Closed-Loop Field Feedback** | Rep outcome validation modal (*Confirmed Proxy*, *False Positive*, etc.) driving continuous ML recalibration. | [![UC-05](docs/screenshots/uc05_field_feedback_learning.png)](docs/SCREENSHOTS.md#uc-05-closed-loop-field-feedback--rolling-calibration) |
| **UC-06: Responsible AI Governance** | Zero-PHI assertion scanner, non-diagnostic disclaimer verification, and immutable compliance audit logs. | [![UC-06](docs/screenshots/uc06_compliance_audit_trail.png)](docs/SCREENSHOTS.md#uc-06-responsible-ai-governance-zero-phi-audit--non-diagnostic-guardrails) |
| **UC-07: Pipeline Orchestration** | On-demand execution of data intake, feature generation, LightGBM scoring, and alert dispatch. | [![UC-07](docs/screenshots/uc07_pipeline_orchestration.png)](docs/SCREENSHOTS.md#uc-07-real-time-machine-learning-pipeline-orchestration) |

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

## 🔬 Core Capabilities & Available Tech Stack

### 1. Technology Architecture
- **Backend Application**: Python 3.10+, FastAPI, Pydantic v2 & Pydantic-Settings, Uvicorn ASGI.
- **Machine Learning & Analytics**: LightGBM, Scikit-learn, Pandas, NumPy, TreeSHAP explainability formulation, Isotonic probability calibration.
- **Frontend & Web Portal**: Modern HTML5 / CSS3 / Vanilla JavaScript Single Page Application (SPA) with a Biopharma Glassmorphic Design System, Google Fonts (`Inter` / `Outfit`), dynamic Target Compression Funnel, HCP 360 Slide-out Drawer, and interactive Feedback Modal.
- **Governance Layer**: Regex-based Zero-PHI scanner and non-diagnostic phrase blacklist linter.
- **Testing & Tooling**: Pytest automated test suite (14/14 tests passing), Jupyter Notebooks, Docker containerization.

### 2. Multi-Agent Microservices

| Sub-Agent Component | Core Responsibility |
| :--- | :--- |
| **1. Data Intake Agent** | Validates, standardizes, and ingests longitudinal claims, lab proxies, referral links, and CRM history. |
| **2. Feature Engineering Agent** | Computes symptom proxy density, diagnostic delay vectors, specialist proximity, and time-to-treatment features. |
| **3. Candidate Scoring Agent** | Trains and applies calibrated probabilistic models (LightGBM/XGBoost) to rank HCPs on candidate likelihood. |
| **4. Explanation Agent** | Generates TreeSHAP-based plain-English signal summaries and confidence tiers for field reps. |
| **5. Next Best Action Agent** | Determines compliant field interventions (e.g., educational detailing, medical science liaison routing, digital touchpoints). |
| **6. CRM Alert Agent** | Formats and dispatches structured JSON payloads for CRM webhooks (Push) and territory-level filtering (Pull). |
| **7. Feedback Learning Agent** | Collects rep validation feedback (*Confirmed Proxy Match*, *False Positive*, *Prior Touchpoint*) to adjust calibration. |
| **8. Governance Guardrail** | Enforces zero-PHI assertion, non-diagnostic phrasing checks, and audit logging before alert release. |

---

## 🚀 Quickstart Guide

### 1. Environment Setup

```bash
# Clone the repository
git clone https://github.com/kiru6006/rare-disease-patient-finding-agent.git
cd rare-disease-patient-finding-agent

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -e . pytest
```

### 2. Generate Synthetic Datasets

Generate a high-fidelity synthetic benchmark dataset of 25,000 HCPs and longitudinal patient journey events in seconds:

```bash
python data/generate_synthetic_data.py
```

### 3. Launch the Interactive Commercial Intelligence Web Portal

Start the FastAPI service which automatically serves the web portal UI at root `/`:

```bash
uvicorn patient_finding_agent.main:app --host 127.0.0.1 --port 8000 --reload
```

- 🌐 **Web Portal**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- 📖 **OpenAPI / Swagger Docs**: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

### 4. Run CLI Demo Mode

```bash
python -m patient_finding_agent.main --demo
```

### 5. Run Automated Tests

```bash
pytest tests/ -v
```

---

## 📊 Example CRM Alert Output

```json
{
  "alert_id": "ALT-20260917-HCP00033",
  "hcp_id": "HCP-00033",
  "hcp_name": "Dr. Charles Davis, MD",
  "specialty": "Cardiology",
  "institution": "University Cardiovascular Institute",
  "territory_id": "TERR-SO-27",
  "priority_tier": "HIGH",
  "candidate_probability_score": 1.0,
  "confidence_level": "HIGH",
  "explanation_summary": "Prioritized due to observable clinical proxy signals: surge in outward patient referrals to regional center of excellence, co-occurring with high concentration of unexplained cardiac, neuropathic, and musculoskeletal symptoms, and co-occurrence of left ventricular hypertrophy and peripheral neuropathy. Confidence level is HIGH. Subject to authorized field review.",
  "top_contributing_signals": [
    {
      "signal_name": "feat_coe_referral_velocity",
      "signal_description": "Surge in outward patient referrals to regional Center of Excellence",
      "attribution_weight": 7.425
    },
    {
      "signal_name": "feat_symptom_triad_count_36m",
      "signal_description": "High concentration of unexplained cardiac, neuropathic, and musculoskeletal symptoms",
      "attribution_weight": 7.35
    },
    {
      "signal_name": "feat_lvh_with_neuropathy_ratio",
      "signal_description": "Co-occurrence of left ventricular hypertrophy and peripheral neuropathy",
      "attribution_weight": 1.85
    }
  ],
  "recommended_action": "Notify Medical Science Liaison for reactive scientific exchange on emerging diagnostic criteria.",
  "suggested_materials": [
    "MAT-PEER-REVIEWED-ATTR-CONSENSUS.pdf",
    "MAT-CLINICAL-TRIAL-UPDATE.pdf"
  ],
  "channel": "CRM_PUSH_ALERT",
  "compliance_verified": true
}
```

---

## 📁 Repository Structure

```text
rare-disease-patient-finding-agent/
├── README.md                                 # Project overview & quickstart
├── pyproject.toml                            # Dependencies and build configuration
├── .gitignore                                # Git ignore rules
├── configs/
│   ├── model_config.yaml                     # ML hyperparameters, features, thresholds
│   ├── alert_rules.yaml                      # Priority tiers, NBA rules, routing
│   └── compliance_rules.yaml                 # Non-diagnostic guardrails & terms blacklist
├── docs/
│   ├── SCREENSHOTS.md                        # Visual use-case walkthrough & screenshot gallery
│   ├── screenshots/                          # High-resolution UI screenshots by use case
│   ├── business_case.md                      # Commercial friction & Trinity case study mapping
│   ├── product_requirements.md               # User personas, PRD, acceptance criteria
│   ├── agent_architecture.md                 # 7-Agent micro-agent design & Mermaid diagrams
│   ├── data_model.md                         # Synthetic schema definitions & data dictionaries
│   ├── ml_approach.md                        # Model formulations, PR-AUC, calibration, SHAP
│   ├── responsible_ai_and_compliance.md      # Non-diagnostic guardrails, HIPAA safe harbor
│   ├── crm_workflow.md                       # Veeva/Salesforce Push & Pull workflows
│   ├── evaluation_plan.md                    # Offline backtesting, A/B pilots, KPIs
│   ├── implementation_plan.md                # 8-Week MVP timeline & team structure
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
│       ├── explanations.py                   # ExplanationAgent: TreeSHAP drivers & summaries
│       ├── next_best_action.py               # NextBestActionAgent: rule & policy engine
│       ├── crm_alerts.py                     # CRMAlertAgent: push/pull dispatching
│       ├── feedback.py                       # FeedbackLearningAgent: loop calibration & PPV
│       ├── governance.py                     # GovernanceGuardrail: non-diagnostic & zero-PHI audit
│       └── static/
│           └── index.html                    # Commercial Intelligence Web Application UI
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

## 🛡️ License

This project is licensed under the MIT License.
