# System Architecture: `PatientFindingAgent`

## 1. Architectural Overview

The **`PatientFindingAgent`** is designed as a modular, decoupled micro-agent system optimized for commercial biopharma life sciences operations. It transforms raw, longitudinal, de-identified healthcare datasets into high-precision, explainable field force alerts while enforcing rigorous governance and compliance guardrails.

The system is organized into **seven core functional agent engines** and an overarching **Governance Guardrail Layer**:

```mermaid
flowchart TD
    subgraph Data Layer [Data Layer: Synthetic / De-Identified Input]
        PE[Patient Journey Events]
        PP[Patient Profiles]
        HP[HCP Profiles]
        CA[CRM History]
        TR[Territory Mappings]
    end

    subgraph Core Agent Pipeline [PatientFindingAgent Engine]
        A1[1. Data Intake Agent]
        A2[2. Feature Engineering Agent]
        A3[3. Candidate Scoring Agent]
        A4[4. Explanation Agent]
        A5[5. Next Best Action Agent]
        A6[6. CRM Alert Agent]
        A7[7. Feedback Learning Agent]
    end

    subgraph Governance Layer [Governance & Compliance Guardrail]
        GG[Compliance & Zero-PHI Guardrail]
        AL[Audit & Lineage Logger]
    end

    subgraph Field Interface [Commercial Field Force & CRM]
        VEEVA[Veeva / Salesforce CRM Push Alerts]
        PULL[Territory Call Planning (Pull)]
        REP[Field / Inside Sales Reps]
        FEEDBACK[Rep Action & Feedback Payload]
    end

    PE --> A1
    PP --> A1
    HP --> A1
    CA --> A1
    TR --> A1

    A1 -->|Validated Dataframes| A2
    A2 -->|HCP-Level Feature Vectors| A3
    A3 -->|Calibrated Probabilities| A4
    A3 -->|Probability Tiers| A5
    A4 -->|SHAP Drivers & Narratives| A5
    A5 -->|Target & Action Pairs| GG

    GG -->|Compliance Approved| A6
    GG -->|Audit Trail Record| AL

    A6 -->|Push Webhook| VEEVA
    A6 -->|Pull Query API| PULL

    VEEVA --> REP
    PULL --> REP

    REP -->|Field Verification & Feedback| FEEDBACK
    FEEDBACK --> A7
    A7 -->|Calibration Updates & False Positive Rules| A3
    A7 -->|Audit Log| AL
```

---

## 2. Micro-Agent Subsystems & Responsibilities

### 2.1. Data Intake Agent (`data_intake.py`)
- **Primary Function**: Ingestion, type-coercion, null-checking, and schema validation of heterogeneous medical and commercial data sources.
- **Key Inputs**:
  - `patient_events.csv` (ICD-10, CPT/HCPCS, NDC/Rx, Lab indicators, Specialist visits)
  - `hcp_profiles.csv` (NPI/HCP ID, Specialty, Affiliated Health System, Decile, Location)
  - `crm_activity.csv` (Historical details, digital touches, last call date)
  - `territories.csv` (Territory ID, Assigned Rep, Regional Director)
- **Key Outputs**: Clean, validated relational DataFrames ready for downstream feature extraction.
- **Fail-Safe Mechanism**: Zero-tolerance validator that halts execution if direct identifiers or malformed mandatory fields are detected.

### 2.2. Feature Engineering Agent (`feature_engineering.py`)
- **Primary Function**: Translates longitudinal patient trajectories into aggregated, tabular HCP-level behavioral and clinical features.
- **Key Feature Families**:
  1. **Symptom Proxy Clustering**: Counts and temporal co-occurrence of precursor symptoms (e.g., neuropathy + unexplained LVH + carpal tunnel).
  2. **Diagnostic Latency**: Median time elapsed between first precursor symptom code and referral/diagnosis.
  3. **Specialist Referral Graph Centrality**: Degree of outgoing patient referrals to regional Centers of Excellence (CoEs).
  4. **Therapy Switching & Refractory Patterns**: Proportion of patients failing first-line standard of care regimens.
  5. **HCP Patient Density**: Relative concentration of candidate-profile patients per individual HCP.
- **Key Output**: Feature matrix $X \in \mathbb{R}^{N \times D}$ where $N$ is the HCP universe ($N \approx 25,000$) and $D$ is the engineered feature dimensionality.

### 2.3. Candidate Scoring Agent (`scoring.py`)
- **Primary Function**: Executes probabilistic machine learning inference to score and rank HCPs based on the likelihood of managing clinically on-label rare disease candidates.
- **Model Architecture**: Calibrated Gradient Boosted Decision Trees (LightGBM / XGBoost) with Isotonic / Platt probability calibration.
- **Thresholding Strategy**:
  - **Tier 1 - HIGH Priority** ($P \ge 0.75$): Top ~4% of HCPs ($\approx 1,000$ HCPs nationwide). Immediate push alert candidates.
  - **Tier 2 - MEDIUM Priority** ($0.50 \le P < 0.75$): Secondary priority for inside sales or digital educational campaigns.
  - **Tier 3 - LOW / MONITOR** ($0.25 \le P < 0.50$): Retained in monitoring pool for future longitudinal signal changes.
  - **Tier 4 - EXCLUDED** ($P < 0.25$): Deprioritized from commercial calling lists.

### 2.4. Explanation Agent (`explanations.py`)
- **Primary Function**: Solves the "black-box" problem by providing clear, clinical-proxy rationales that commercial field reps can easily understand.
- **Mechanism**:
  - Computes exact **TreeSHAP (SHapley Additive exPlanations)** values for the top 3–5 positive feature drivers for each HCP.
  - Maps numerical feature names to human-readable clinical narratives (e.g., `feat_lvh_neuropathy_cluster_36m` $\to$ `"High concentration of unexplained LVH co-occurring with peripheral neuropathy within 36 months"`).
  - Categorizes overall signal confidence into `HIGH`, `MEDIUM`, or `EMERGING`.

### 2.5. Next Best Action Agent (`next_best_action.py`)
- **Primary Function**: Context-aware decision engine that combines HCP priority, specialty, channel preference, and recent CRM history to determine the optimal field engagement.
- **Action Decision Matrix**:
  - *High Priority + No Contact in >30 Days* $\to$ **"Schedule in-person clinical detailing on differential diagnostic markers"**
  - *High Priority + Active Detailing within 14 Days* $\to$ **"Deliver follow-up digital disease awareness packet & diagnostic testing locator"**
  - *High Priority + Academic / CoE Specialist* $\to$ **"Notify Medical Science Liaison (MSL) for scientific exchange"**
  - *Medium Priority + Community Practice* $\to$ **"Inside Sales virtual outreach & medical education webinar invite"**
  - *Low Priority / Rep Reported False Positive* $\to$ **"Deprioritize and monitor for signal changes"**

### 2.6. CRM Alert Agent (`crm_alerts.py`)
- **Primary Function**: Assembles prioritized targets, explanations, and action recommendations into standard CRM payloads.
- **Delivery Modes**:
  - **Push Mode**: Dispatches urgent webhooks to CRM systems when an HCP crosses the High-Priority threshold.
  - **Pull Mode**: Supplies REST API endpoints for territory-based query filtering during weekly field call planning.

### 2.7. Feedback Learning Agent (`feedback.py`)
- **Primary Function**: Closes the operational loop by ingesting structured feedback directly from field sales and inside reps.
- **Feedback Categories**:
  - `CONFIRMED_PROXY_MATCH`: Rep validated that the physician has relevant patients under active differential workup.
  - `FALSE_POSITIVE`: Physician does not see relevant disease area or patients were miscoded.
  - `ALREADY_ENGAGED`: Account is already being actively managed by another team.
  - `NEEDS_MORE_EVIDENCE`: Rep requested deeper referral pathway data.
- **Adaptive Action**: Updates HCP suppression lists, calculates territory-level precision, and triggers retraining cycles when feedback thresholds are met.

---

## 3. Human-in-the-Loop (HITL) Governance Checkpoints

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

1. **Checkpoint 1 (Pre-Scoring Data Ingestion)**: Automated schema contract validation and PHI scanning before data enters the feature store.
2. **Checkpoint 2 (Model Validation & Calibration)**: Data science lead inspects calibration curves, top-decile lift, and false-positive rates before deploying updated model weights.
3. **Checkpoint 3 (Alert Compliance Linting)**: The `GovernanceGuardrail` scans 100% of alert payloads for prohibited diagnostic terminology and PHI leakage.
4. **Checkpoint 4 (Field Rep Review)**: The field rep retains full human discretion to accept, dismiss, or modify the recommended call plan.

---

## 4. Deployment Architecture

The system can be deployed as a containerized microservice suite:

```
+----------------------------------------------------------------------------------------------------+
|                                  Production Deployment Topology                                    |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ Client / CRM Webhook / UI ]                                                                     |
|                |                                                                                   |
|                v                                                                                   |
|  [ Ingress / Reverse Proxy (NGINX / Envoy) ]                                                       |
|                |                                                                                   |
|                v                                                                                   |
|  [ FastAPI Application Server (Uvicorn / Gunicorn) ]                                                |
|       |                     |                       |                                              |
|       v                     v                       v                                              |
|  [ Scoring Engine ]   [ Explainability Engine ] [ Governance Engine ]                              |
|       |                     |                       |                                              |
|       +---------------------+-----------------------+                                              |
|                             |                                                                      |
|                             v                                                                      |
|  [ Storage Layer: PostgreSQL (Metadata/CRM) | Redis (Cache/Rate Limit) | Object Store (Artifacts) ]|
|                             |                                                                      |
|                             v                                                                      |
|  [ Scheduled Orchestration: Prefect / Airflow (Weekly Batch Scoring Jobs) ]                        |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```
