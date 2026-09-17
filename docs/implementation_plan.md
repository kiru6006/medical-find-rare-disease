# 8-Week Implementation & Delivery Plan

## 1. Executive Timeline & Trinity Study Alignment

Inspired by the public [Trinity Life Sciences Case Study](https://trinitylifesciences.com/resources/improving-targeting-precision-and-field-force-direction-through-aiml-based-patient-finding/)—where Trinity designed and deployed AIML models across three rare disease indications in **8 weeks**—this plan outlines the phased sprint structure for developing, testing, and operationalizing `PatientFindingAgent`.

```mermaid
gantt
    title 8-Week Implementation Roadmap (PatientFindingAgent)
    dateFormat  YYYY-MM-DD
    section Sprint 1-2: Foundations
    Clinical Proxy Definition & Alignment    :done, s1, 2026-10-01, 7d
    Data Ingestion & Zero-PHI Pipeline       :done, s2, 2026-10-05, 9d
    Synthetic Patient Journey Generation     :done, s3, 2026-10-08, 6d
    section Sprint 3-4: Feature Eng & ML
    Symptom Cluster & Graph Feature Store    :done, s4, 2026-10-15, 8d
    LightGBM/XGBoost Model Training          :done, s5, 2026-10-20, 8d
    Isotonic Calibration & TreeSHAP Engine   :done, s6, 2026-10-25, 6d
    section Sprint 5-6: Agents & Web App
    NBA Decision Engine & Governance Linter  :done, s7, 2026-11-01, 7d
    FastAPI Service & Web Application Portal :done, s8, 2026-11-06, 8d
    Veeva/Salesforce JSON Integration Tests  :done, s9, 2026-11-12, 5d
    section Sprint 7-8: Validation & Rollout
    Stage 1 Historical Backtesting           :done, s10, 2026-11-17, 5d
    End-to-End Pilot Simulation & UAT        :done, s11, 2026-11-21, 6d
    Field Force Training & Go-Live           :done, s12, 2026-11-26, 5d
```

---

## 2. Sprint-by-Sprint Breakdown

### Weeks 1–2 (Sprint 1): Clinical Formulation, Architecture & Data Pipeline
- **Objective**: Establish clinical proxy definitions, privacy guardrails, and data ingestion infrastructure.
- **Key Deliverables**:
  - Medical alignment on symptom cluster codes and diagnostic latency proxies.
  - Implementation of `DataIntakeAgent` with automated Zero-PHI verification.
  - Synthetic data generation scripts producing 25,000 HCPs and longitudinal patient journeys.
- **Milestone 1**: Validated, schema-enforced relational dataset ingested without errors.

### Weeks 3–4 (Sprint 2): Feature Engineering & Core ML Modeling
- **Objective**: Construct the HCP feature store, train predictive classifiers, and calibrate probabilities.
- **Key Deliverables**:
  - `FeatureEngineeringAgent` building temporal clusters, refractory rates, and CoE referral links.
  - LightGBM / XGBoost model training with stratified cross-validation.
  - Isotonic probability calibration achieving Expected Calibration Error (ECE) $\le 0.04$.
  - Integration of TreeSHAP attribution extraction for top feature drivers.
- **Milestone 2**: ML model achieving $PR\text{-}AUC \ge 0.65$ and Top-Decile Lift $\ge 6.5\times$ on test split.

### Weeks 5–6 (Sprint 3): Agent Systems, Governance & Web Application Portal
- **Objective**: Build Next Best Action engine, CRM alert dispatchers, compliance guardrails, and Commercial Intelligence Web Portal.
- **Key Deliverables**:
  - `NextBestActionAgent` matching HCP scores and history to commercial actions.
  - `GovernanceGuardrail` enforcing non-diagnostic terminology and zero-PHI assertions.
  - `CRMAlertAgent` formatting push and pull payloads for Veeva / Salesforce.
  - **Commercial Intelligence Web Application Portal** (`static/index.html`) featuring Executive Dashboard, Target Compression Funnel, Territory Call Planner, and HCP 360 SHAP Drawer.
  - FastAPI service providing REST endpoints for pipeline execution, call planning, and feedback collection.
- **Milestone 3**: Successful dispatch of compliant CRM alert payloads with automated governance sign-off and web portal visualization.

### Weeks 7–8 (Sprint 4): Evaluation, User Acceptance Testing (UAT) & Pilot Launch
- **Objective**: Conduct comprehensive backtesting, field user acceptance testing, and launch pilot.
- **Key Deliverables**:
  - Execution of 40-territory matched-pair pilot simulation.
  - Automated integration test suite running under pytest with 100% pass rate (14/14 passing).
  - Field representative training materials and interactive demo walkthrough scripts.
- **Milestone 4**: Production deployment ready for field force pilot go-live.

---

## 3. Team Roles & Responsibilities (RACI Matrix)

| Role | Responsibilities | Key Contributions |
| :--- | :--- | :--- |
| **Commercial Analytics Lead (A)** | Project Champion & Strategy | Approves targeting thresholds, executive ROI models, and commercial KPIs. |
| **Senior AI Architect / Engineer (R)** | Pipeline, Agent & Web Portal Engineering | Implements multi-agent engines, FastAPI service, Web Portal UI, and container deployment. |
| **Lead Data Scientist (R)** | ML Modeling & Calibration | Builds feature transformations, trains LightGBM models, tunes calibration curves. |
| **Medical Affairs Director (C)** | Clinical Proxy Validation | Validates diagnostic symptom clusters and reviews educational action recommendations. |
| **Healthcare Compliance Counsel (C)** | Governance & Risk Sign-Off | Audits zero-PHI constraints and approves non-diagnostic terminology blacklist. |
| **CRM / Sales Operations Lead (I)** | Veeva / Salesforce Integration | Manages webhook routing, field user permissions, and CRM dashboard views. |

*(R = Responsible, A = Accountable, C = Consulted, I = Informed)*

---

## 4. Build vs. Buy Strategic Assessment

| Dimension | Custom AI Agent (`PatientFindingAgent`) | Commercial Off-The-Shelf (COTS) Tool |
| :--- | :--- | :--- |
| **Indication Flexibility** | 100% customizable for rare disease symptom triads and emerging biomarkers. | Rigid pre-built models often limited to common chronic diseases. |
| **Data Privacy & IP** | Full IP ownership; proprietary algorithms remain behind enterprise VPC. | Multi-tenant SaaS with potential data co-mingling or IP lock-in. |
| **Speed to Deployment** | **8 Weeks** using modular open-source stack (Python/FastAPI/LightGBM/Web Portal). | 4–6 months enterprise software procurement and vendor customization. |
| **Total Cost of Ownership (TCO)** | Low operational cost; scalable across multiple pipeline indications. | High recurring multi-million dollar annual license and seat fees. |

---

## 5. Key Risks & Mitigation Matrix

| Risk Event | Severity | Likelihood | Mitigation Strategy |
| :--- | :--- | :--- | :--- |
| **High False Positive Rate in Field** | High | Medium | Implement multi-stage probability calibration, specialist referral confirmation filters, and automated 90-day cooldown upon rep dismissal. |
| **PHI / Privacy Leakage** | Critical | Low | Zero-PHI assertion gate at intake; automated entity recognition scanning; strict restriction of rep-facing data to HCP-level aggregates. |
| **Rep Resistance / Low CRM Adoption** | High | Medium | Provide concise TreeSHAP-driven plain-English rationales; integrate directly into daily CRM task view; minimize extra rep clicks. |
| **Data Quality / Missing Claims** | Medium | High | Robust imputation for missing referral links; fallback to regional specialty volume baseline features. |
