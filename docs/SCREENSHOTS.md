# 📸 Visual Walkthrough & Use Case Gallery

This document provides a comprehensive visual walkthrough of the **Rare Disease Patient Finding AI Agent (`rare-disease-patient-finding-agent`)**, demonstrating how commercial field forces, commercial operations leaders, and Medical Science Liaisons (MSLs) leverage AI-powered precision targeting while maintaining strict Non-Diagnostic and Zero-PHI compliance.

---

## 📑 Table of Contents
1. [UC-01: Executive Portfolio Intelligence & Target Funnel](#uc-01-executive-portfolio-intelligence--target-funnel)
2. [UC-02: Territory Call Planner & Multi-Attribute HCP Prioritization](#uc-02-territory-call-planner--multi-attribute-hcp-prioritization)
3. [UC-03: HCP 360 & TreeSHAP Feature Attribution Waterfall](#uc-03-hcp-360--treeshap-feature-attribution-waterfall)
4. [UC-04: Next Best Action (NBA) Engine & Veeva CRM Dispatch](#uc-04-next-best-action-nba-engine--veeva-crm-dispatch)
5. [UC-05: Closed-Loop Field Feedback & Rolling Calibration](#uc-05-closed-loop-field-feedback--rolling-calibration)
6. [UC-06: Responsible AI Governance, Zero-PHI Audit & Non-Diagnostic Guardrails](#uc-06-responsible-ai-governance-zero-phi-audit--non-diagnostic-guardrails)
7. [UC-07: Real-Time Machine Learning Pipeline Orchestration](#uc-07-real-time-machine-learning-pipeline-orchestration)

---

## UC-01: Executive Portfolio Intelligence & Target Funnel

### 🎯 Business Objective
Commercial leadership needs visibility across national and regional disease prevalence signals to allocate field force bandwidth efficiently and monitor the compression of massive provider universes into actionable target lists.

### 🌟 Key Highlights
- **Target Compression Funnel**: Visually demonstrates narrowing a universe of **25,480 total HCPs** down to **1,020 prioritized targets** and **420 active CRM alerts** (a 25x efficiency improvement).
- **Executive KPI Cards**: Real-time summary of Total Monitored HCPs, High-Priority Candidates, Generated Alerts, and Precision @ Top 10% (88.4%).
- **Regional Concentration Map & Status**: Dynamic breakdown across Northeast, Midwest, South, and West commercial regions.

![UC-01 Executive Dashboard](screenshots/uc01_executive_dashboard.png)

---

## UC-02: Territory Call Planner & Multi-Attribute HCP Prioritization

### 🎯 Business Objective
Field sales representatives and account managers require localized, filtered call lists that rank healthcare providers by objective, calibrated rare-disease candidate likelihood rather than legacy volume deciles.

### 🌟 Key Highlights
- **Multi-Attribute Filters**: Interactive filtering by commercial territory (e.g., `TERR-NE-01`, `TERR-SO-27`), medical specialty (Cardiology, Neurology, Rheumatology), and priority tier (`HIGH`, `MEDIUM`, `LOW`).
- **Target Prioritization Table**: Displays HCP name, NPI, clinical institution, probability score badge, and high-level clinical proxy driver summary.
- **Action Triggers**: One-click slide-out inspection (`HCP 360`) and outcome logging (`Feedback`).

![UC-02 Territory Call Planner](screenshots/uc02_territory_call_planner.png)

---

## UC-03: HCP 360 & TreeSHAP Feature Attribution Waterfall

### 🎯 Business Objective
To build field rep trust and ensure compliant, informed scientific detailing, representatives need transparent, explainable rationale behind why an HCP was flagged.

### 🌟 Key Highlights
- **HCP 360 Slide-Out Drawer**: Detailed profile with calibrated candidate probability score and confidence tier.
- **TreeSHAP Signal Drivers**: Quantitative breakdown of positive and negative feature attributions (e.g., *Center of Excellence Referral Surge (+7.42)*, *Unexplained Symptom Triad Density (+7.35)*, *LVH + Neuropathy Co-occurrence (+1.85)*).
- **Plain-English Signal Synthesis**: Automated natural language summary tailored for field reps without displaying any patient-level PHI.

![UC-03 HCP 360 & TreeSHAP Waterfall](screenshots/uc03_hcp_360_shap_waterfall.png)

---

## UC-04: Next Best Action (NBA) Engine & Veeva CRM Dispatch

### 🎯 Business Objective
Automate compliant downstream execution by mapping ML-derived provider signals to approved promotional and medical education interventions.

### 🌟 Key Highlights
- **Rule-Governed Recommendation**: Dynamic suggestion of next step (e.g., *"Notify Medical Science Liaison for reactive scientific exchange on emerging diagnostic criteria"*).
- **Approved Educational Materials**: Direct links to MLR-approved assets (e.g., `MAT-PEER-REVIEWED-ATTR-CONSENSUS.pdf`).
- **One-Click CRM Push Integration**: Seamless push dispatch into Veeva CRM / Salesforce Health Cloud with instant UI alert toast confirmation.

![UC-04 Next Best Action & CRM Push](screenshots/uc04_next_best_action_crm_push.png)

---

## UC-05: Closed-Loop Field Feedback & Rolling Calibration

### 🎯 Business Objective
Bridge the gap between algorithmic predictions and field reality by capturing representative qualitative feedback to recalibrate future probability models.

### 🌟 Key Highlights
- **Feedback Collection Modal**: Field reps easily log interaction outcomes (*Confirmed Candidates*, *Suspected / Under Evaluation*, *False Alarm / Alternate Etiology*, *Already Diagnosed / On-Therapy*).
- **Qualitative Field Notes**: Structured text area for contextual observations without entering patient identifiers.
- **Live PPV Recalculation**: Submissions immediately update the rolling field validation accuracy metric.

![UC-05 Field Feedback & Learning Loop](screenshots/uc05_field_feedback_learning.png)

---

## UC-06: Responsible AI Governance, Zero-PHI Audit & Non-Diagnostic Guardrails

### 🎯 Business Objective
Ensure commercial analytics strictly adhere to healthcare compliance regulations (HIPAA Safe Harbor, FDA promotional boundaries, and non-diagnostic policies).

### 🌟 Key Highlights
- **Non-Diagnostic Guardrail Assertion**: Prominent system banners and payload headers certifying the tool is for commercial targeting only, not clinical diagnostics.
- **Regex Zero-PHI Scanner**: Automated continuous auditing verifying zero patient identifiable information enters prompts, UI tables, or CRM alert payloads.
- **Immutable Audit Trail**: Verifiable cryptographic payload hashes and compliance timestamps for every generated alert.

![UC-06 Responsible AI & Audit Trail](screenshots/uc06_compliance_audit_trail.png)

---

## UC-07: Real-Time Machine Learning Pipeline Orchestration

### 🎯 Business Objective
Enable analytics engineers and commercial operations teams to trigger synthetic data ingestion, feature re-computation, LightGBM model re-scoring, and alert generation on demand.

### 🌟 Key Highlights
- **On-Demand Pipeline Execution**: Trigger full batch scoring with a single click (`Run Pipeline`).
- **Live Visual Status Indicators**: Real-time notification toasts and status badges reflecting end-to-end multi-agent orchestration.
- **Seamless Refresh**: Instant dashboard KPI updates reflecting fresh claims, lab proxies, and referral graph connections.

![UC-07 Pipeline Orchestration](screenshots/uc07_pipeline_orchestration.png)

---

## 🛠️ Reproduction & Automated Capture

All screenshots can be re-generated automatically at any time using the headless Playwright automation script included in the repository:

```bash
# 1. Start the web application
uvicorn src.patient_finding_agent.main:app --port 8000

# 2. In another terminal, run Playwright screenshot script
python docs/capture_rare_disease_screenshots.py
```
