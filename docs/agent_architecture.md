# System Architecture: `PatientFindingAgent`

## 1. Architectural Overview

The **`PatientFindingAgent`** is designed as a modular, enterprise-grade multi-agent system optimized for commercial biopharma life sciences operations. It transforms raw, longitudinal, de-identified healthcare datasets into high-precision, explainable field force alerts while enforcing rigorous governance and compliance guardrails.

The system is structured across **seven comprehensive architectural layers**:

```
+========================================================================================================+
|                                PATIENTFINDINGAGENT: 7-LAYER AI ARCHITECTURE                            |
+========================================================================================================+
|                                                                                                        |
|  [ LAYER 7: PRESENTATION & FIELD INTERACTION LAYER ]                                                   |
|  • Commercial Intelligence Web Portal (SPA) • Veeva CRM Push Alerts • Salesforce Health Cloud Pull     |
|                                                                                                        |
|  [ LAYER 6: RESPONSIBLE AI, GOVERNANCE & SAFETY GUARDRAIL LAYER ]                                      |
|  • HIPAA Safe Harbor Zero-PHI Scanner • Non-Diagnostic Phrase Linter • Demographic Fairness (DIR)      |
|                                                                                                        |
|  [ LAYER 5: AUTONOMOUS MULTI-AGENT ORCHESTRATION LAYER ]                                               |
|  • 7 Micro-Agents (`DataIntake`, `Features`, `Scoring`, `Explain`, `NBA`, `CRM`, `Feedback`)          |
|                                                                                                        |
|  [ LAYER 4: PRESCRIPTIVE NEXT BEST ACTION (NBA) POLICY LAYER ]                                         |
|  • Context-aware channel routing • Institutional tiering (Academic CoE vs. Community Practice)         |
|                                                                                                        |
|  [ LAYER 3: GENERATIVE AI & COGNITIVE SYNTHESIS LAYER ]                                                |
|  • LLM Clinical Briefing Generator (Gemini / GenAI) • Field Detailing Dialogue Anchors                 |
|                                                                                                        |
|  [ LAYER 2: EXPLAINABLE AI (XAI) & ATTRIBUTION LAYER ]                                                 |
|  • TreeSHAP (SHapley Additive exPlanations) • Feature Attributions (φ_j) vs. Baseline Prior            |
|                                                                                                        |
|  [ LAYER 1: PREDICTIVE MACHINE LEARNING & GRAPH FEATURE LAYER ]                                        |
|  • Calibrated Gradient Boosted Trees (LightGBM/XGBoost) • Diagnostic Latency • Referral Graph GNN      |
|                                                                                                        |
+========================================================================================================+
```

---

## 2. End-to-End System Data Flow

```mermaid
flowchart TD
    subgraph Layer5_Data [Data & Feature Store Layer]
        PE[Patient Journey Events]
        PP[Patient Profiles]
        HP[HCP Profiles]
        CA[CRM History]
        TR[Territory Mappings]
    end

    subgraph Layer3_Agents [Autonomous Multi-Agent Pipeline]
        A1[1. Data Intake Agent]
        A2[2. Feature Engineering Agent]
        A3[3. Candidate Scoring Agent]
        A4[4. Explanation Agent - TreeSHAP]
        A5[5. Next Best Action Agent]
        A6[6. CRM Alert Agent]
        A7[7. Feedback Learning Agent]
    end

    subgraph Layer4_Governance [Governance & Compliance Guardrail]
        GG[Compliance & Zero-PHI Guardrail]
        AL[Audit & Lineage Logger]
    end

    subgraph Layer1_Presentation [Presentation & Field Interaction Layer]
        WEB[Commercial Intelligence Web Portal]
        VEEVA[Veeva / Salesforce CRM Push Alerts]
        PULL[Territory Call Planning - Pull API]
        REP[Field / Inside Sales Reps]
        FEEDBACK[Rep Action & Feedback Payload]
    end

    PE --> A1
    PP --> A1
    HP --> A1
    CA --> A1
    TR --> A1

    A1 -->|Validated Datasets| A2
    A2 -->|HCP-Level Feature Vectors| A3
    A3 -->|Calibrated Probabilities| A4
    A3 -->|Probability Tiers| A5
    A4 -->|TreeSHAP Drivers & Narratives| A5
    A5 -->|Target & Action Pairs| GG

    GG -->|Compliance Approved| A6
    GG -->|Audit Trail Record| AL

    A6 -->|Push Webhook| VEEVA
    A6 -->|Pull Query API| PULL
    A6 -->|Static & REST API| WEB

    WEB --> REP
    VEEVA --> REP
    PULL --> REP

    REP -->|Field Verification & Feedback| FEEDBACK
    FEEDBACK --> A7
    A7 -->|Calibration Updates & Cooldowns| A3
    A7 -->|Audit Log| AL
```

---

## 3. Micro-Agent Subsystems & Responsibilities

### 3.1. Data Intake Agent (`data_intake.py`)
- **Primary Function**: Ingestion, type-coercion, null-checking, and schema validation of heterogeneous medical and commercial data sources.
- **Key Inputs**:
  - `patient_events.csv` (ICD-10, CPT/HCPCS, NDC/Rx, Lab indicators, Specialist visits)
  - `hcp_profiles.csv` (NPI/HCP ID, Specialty, Affiliated Health System, Decile, Location)
  - `crm_activity.csv` (Historical details, digital touches, last call date)
  - `territories.csv` (Territory ID, Assigned Rep, Regional Director)
- **Key Outputs**: Clean, validated relational datasets ready for downstream feature extraction.
- **Fail-Safe Mechanism**: Zero-tolerance validator that halts execution if direct identifiers or malformed mandatory fields are detected.

### 3.2. Feature Engineering Agent (`feature_engineering.py`)
- **Primary Function**: Translates longitudinal patient trajectories into aggregated, tabular HCP-level behavioral and clinical features.
- **Key Feature Families**:
  1. **Symptom Proxy Clustering**: Counts and temporal co-occurrence of precursor symptoms (e.g., neuropathy + unexplained LVH + carpal tunnel).
  2. **Diagnostic Latency**: Median time elapsed between first precursor symptom code and referral/diagnosis.
  3. **Specialist Referral Graph Centrality**: Degree of outgoing patient referrals to regional Centers of Excellence (CoEs).
  4. **Therapy Switching & Refractory Patterns**: Proportion of patients failing first-line standard of care regimens.
  5. **HCP Patient Density**: Relative concentration of candidate-profile patients per individual HCP.
- **Key Output**: Feature matrix $X \in \mathbb{R}^{N \times D}$ where $N$ is the HCP universe ($N = 25,000$) and $D$ is the engineered feature dimensionality.

### 3.3. Candidate Scoring Agent (`scoring.py`)
- **Primary Function**: Executes probabilistic machine learning inference to score and rank HCPs based on the likelihood of managing clinically on-label rare disease candidates.
- **Model Architecture**: Calibrated Gradient Boosted Decision Trees (LightGBM / XGBoost) with Isotonic / Platt probability calibration.
- **Thresholding Strategy**:
  - **Tier 1 - HIGH Priority** ($P \ge 0.75$): Top ~4% of HCPs ($\approx 1,000$ HCPs nationwide). Immediate push alert candidates.
  - **Tier 2 - MEDIUM Priority** ($0.50 \le P < 0.75$): Secondary priority for inside sales or digital educational campaigns.
  - **Tier 3 - LOW / MONITOR** ($0.25 \le P < 0.50$): Retained in monitoring pool for future longitudinal signal changes.
  - **Tier 4 - EXCLUDED** ($P < 0.25$): Deprioritized from commercial calling lists.

### 3.4. Explanation Agent (`explanations.py`)
- **Primary Function**: Solves the "black-box" problem by providing clear, clinical-proxy rationales that commercial field reps can easily understand.
- **Mechanism**:
  - Computes exact **TreeSHAP (SHapley Additive exPlanations)** values for the top 3–5 positive feature drivers for each HCP.
  - Maps numerical feature names to human-readable clinical narratives (e.g., `feat_lvh_neuropathy_cluster_36m` $\to$ `"High concentration of unexplained LVH co-occurring with peripheral neuropathy within 36 months"`).
  - Categorizes overall signal confidence into `HIGH`, `MEDIUM`, or `EMERGING`.

### 3.5. Next Best Action Agent (`next_best_action.py`)
- **Primary Function**: Context-aware decision engine that combines HCP priority, specialty, channel preference, and recent CRM history to determine the optimal field engagement.
- **Action Decision Matrix**:
  - *High Priority + No Contact in >30 Days* $\to$ **"Schedule in-person clinical detailing on differential diagnostic markers"**
  - *High Priority + Active Detailing within 14 Days* $\to$ **"Deliver follow-up digital disease awareness packet & diagnostic testing locator"**
  - *High Priority + Academic / CoE Specialist* $\to$ **"Notify Medical Science Liaison (MSL) for scientific exchange"**
  - *Medium Priority + Community Practice* $\to$ **"Inside Sales virtual outreach & medical education webinar invite"**
  - *Low Priority / Rep Reported False Positive* $\to$ **"Deprioritize and monitor for signal changes"**

### 3.6. CRM Alert Agent (`crm_alerts.py`)
- **Primary Function**: Assembles prioritized targets, explanations, and action recommendations into standard CRM payloads.
- **Delivery Modes**:
  - **Push Mode**: Dispatches urgent webhooks to CRM systems when an HCP crosses the High-Priority threshold.
  - **Pull Mode**: Supplies REST API endpoints for territory-based query filtering during weekly field call planning.

### 3.7. Feedback Learning Agent (`feedback.py`)
- **Primary Function**: Closes the operational loop by ingesting structured feedback directly from field sales and inside reps.
- **Feedback Categories**:
  - `CONFIRMED_PROXY_MATCH`: Rep validated that the physician has relevant patients under active differential workup.
  - `FALSE_POSITIVE`: Physician does not see relevant disease area or patients were miscoded.
  - `ALREADY_ENGAGED`: Account is already being actively managed by another team.
  - `NEEDS_MORE_EVIDENCE`: Rep requested deeper referral pathway data.
- **Adaptive Action**: Updates HCP suppression lists, calculates territory-level precision (rolling PPV), and triggers retraining cycles when feedback thresholds are met.

---

## 4. Full-Stack Enterprise Layer & Repository Mapping

| Architecture Layer | Physical File / Directory Path | Role & Technologies |
| :--- | :--- | :--- |
| **1. Frontend Layer** | [`src/patient_finding_agent/static/index.html`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/static/index.html) | Single Page Application (HTML5, CSS3, JS, Glassmorphism, Google Fonts `Inter`/`Outfit`, responsive KPI cards, Funnel chart, HCP 360 Drawer). |
| **2. Backend & API Layer** | [`src/patient_finding_agent/main.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/main.py)<br>[`src/patient_finding_agent/config.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/config.py)<br>[`src/patient_finding_agent/schemas.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/schemas.py) | FastAPI application server, Uvicorn ASGI, Pydantic v2 schemas, CORS middleware, REST endpoints, and static file hosting. |
| **3. AI & Agent Subsystems** | [`src/patient_finding_agent/scoring.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/scoring.py)<br>[`src/patient_finding_agent/explanations.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/explanations.py)<br>[`src/patient_finding_agent/feature_engineering.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/feature_engineering.py)<br>[`src/patient_finding_agent/next_best_action.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/next_best_action.py)<br>[`src/patient_finding_agent/feedback.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/feedback.py)<br>[`src/patient_finding_agent/crm_alerts.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/crm_alerts.py) | 7 modular micro-agents, calibrated LightGBM/XGBoost probabilistic classification, TreeSHAP feature attributions, Next Best Action rules, and feedback calibration. |
| **4. Governance & Safety** | [`src/patient_finding_agent/governance.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/governance.py)<br>[`configs/compliance_rules.yaml`](file:///Users/apple/projects/rare-disease-patient-finding-agent/configs/compliance_rules.yaml) | Zero-PHI regex scanner (HIPAA Safe Harbor), Non-Diagnostic phrase blacklisting linter, and audit log manager. |
| **5. Data & Storage Layer** | [`data/generate_synthetic_data.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/data/generate_synthetic_data.py)<br>[`data/synthetic/`](file:///Users/apple/projects/rare-disease-patient-finding-agent/data/synthetic/)<br>[`src/patient_finding_agent/data_intake.py`](file:///Users/apple/projects/rare-disease-patient-finding-agent/src/patient_finding_agent/data_intake.py) | Fast zero-dependency CSV synthetic data generation engine and ingestion validator (25,000 HCPs, 15,000 patients, 67,380 events). |
| **6. Testing & Quality** | [`tests/`](file:///Users/apple/projects/rare-disease-patient-finding-agent/tests/) | Pytest automated test suite covering schemas, features, scoring, alerts, and governance (**14/14 tests passing**). |
| **7. Infrastructure & Deployment** | [`docker/Dockerfile`](file:///Users/apple/projects/rare-disease-patient-finding-agent/docker/Dockerfile)<br>[`docker/docker-compose.yml`](file:///Users/apple/projects/rare-disease-patient-finding-agent/docker/docker-compose.yml)<br>[`pyproject.toml`](file:///Users/apple/projects/rare-disease-patient-finding-agent/pyproject.toml) | Containerized Docker packaging, dependency management, and local/cloud execution scaffolding. |

---

## 5. Human-in-the-Loop (HITL) Governance Checkpoints

```
+----------------------------------------------------------------------------------------------------+
|                                  Human-in-the-Loop (HITL) Architecture                             |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ Data Ingestion ] ---> [ Data Engineer Validation ] (Zero-PHI & Quality Check)                   |
|                                     |                                                              |
|  [ Model Scoring  ] ---> [ Commercial Analytics Review ] (Calibration, Drift & PR-AUC Verification)|
|                                     |                                                              |
|  [ Alert Drafts   ] ---> [ Automated Compliance Guardrail ] (Zero PHI & Non-Diagnostic Linting)    |
|                                     |                                                              |
|  [ CRM Alert Push ] ---> [ Field Sales Rep Human Review ] (Rep decides whether to accept action)   |
|                                     |                                                              |
|  [ Rep Feedback   ] ---> [ Analytics & Medical Review ] (Quarterly Model Retraining & Audit)       |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 6. Deployment Architecture

```
+----------------------------------------------------------------------------------------------------+
|                                  Production Deployment Topology                                    |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ Browser / iPad Client (Field Reps & Brand Directors) ]                                          |
|                |                                                                                   |
|                v                                                                                   |
|  [ Ingress / Reverse Proxy (NGINX / Envoy) ]                                                       |
|                |                                                                                   |
|                v                                                                                   |
|  [ FastAPI Application Server (Uvicorn / Gunicorn) ]                                                |
|   ├── Static File Handler (`/` -> `static/index.html`)                                             |
|   ├── REST Endpoints (`/api/dashboard/stats`, `/api/territories`, `/alerts`, `/feedback`)         |
|   ├── Core Sub-Agents (Intake, Features, Scoring, TreeSHAP, NBA, CRM, Feedback)                    |
|   └── Governance & Compliance Guardrail                                                            |
|                |                                                                                   |
|                v                                                                                   |
|  [ Storage Layer: In-Memory / PostgreSQL / Redis / MLflow Artifacts ]                              |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```
