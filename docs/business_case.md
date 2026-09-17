# Business Case: AIML-Based Rare Disease Patient Finding

## 1. Executive Problem Statement

In biopharmaceutical commercialization, launching and growing therapies for rare diseases (defined as conditions affecting fewer than 200,000 individuals in the United States, or fewer than 5 in 10,000 in the EU) represents a unique and formidable challenge. 

Unlike broad primary care or common specialty markets where prescription volume (Rx deciles) clearly indicates high-value targets, rare disease patients are:
- **Widely dispersed** across thousands of non-specialist practices and regional health systems.
- **Undiagnosed or misdiagnosed** for an average of 4.8 to 7.3 years (the classic "diagnostic odyssey").
- **Clinically complex**, exhibiting subtle symptom clusters (e.g., unexplained neuropathies, heart failure with preserved ejection fraction, renal insufficiency) that precede formal diagnosis.
- **Hidden in administrative data**, as ICD-10 codes specific to the rare condition often do not exist prior to or at the time of initial therapy launch.

As a result, commercial organizations face extreme commercial inefficiency:
- **Massive Target Universe**: Commercial operations default to broad decile lists covering **25,000+ Healthcare Providers (HCPs)**.
- **Extremely Low Hit Rate**: Fewer than 2–4% of visited HCPs actually manage a clinically eligible patient candidate.
- **High Rep Fatigue & Attrition**: Field representatives spend valuable bandwidth calling on physicians who have never encountered a candidate patient.
- **Delayed Patient Access**: Potentially eligible patients suffer irreversible disease progression while physicians remain unaware of new diagnostic markers and therapies.

---

## 2. Why Traditional Targeting Fails in Rare Disease

Traditional biopharma commercial targeting relies on historical brand or market basket volume deciling (e.g., Quintiles/Deciles 1–10). In rare disease, this approach fails due to four structural breakdowns:

```
+----------------------------------------------------------------------------------------------------+
|                                Traditional vs. AIML Patient Finding                                |
+----------------------------------------------------------------------------------------------------+
| TRADITIONAL DECILING                           AIML-BASED PATIENT FINDING                          |
| - Relies on historical brand/class volume      - Discovers latent clinical symptom clusters        |
| - High-volume HCPs prioritized blindly        - Evaluates longitudinal diagnostic trajectories    |
| - 25,000+ HCP target universe                  - Narrows focus to ~1,000 high-probability HCPs     |
| - Low conversion (~2-3% relevant calls)        - 4x-8x higher precision in candidate identification|
| - Zero signal explainability for reps          - Delivers contextual, explainable CRM alerts       |
| - Static quarterly refresh                     - Dynamic weekly/monthly CRM push & pull updates    |
+----------------------------------------------------------------------------------------------------+
```

### 1. The "Zero Volume" Paradox at Launch
When a breakthrough rare disease therapy is newly approved, historical prescribing volume for that brand is zero. Standard syndicated claims volume (e.g., IQVIA Xponent) cannot identify which physician will see the next eligible patient.

### 2. The Misdiagnosis Trap
Patients with conditions such as Transthyretin Amyloidosis (ATTR-CM), Fabry Disease, or Hereditary Angioedema (HAE) are routinely treated under generic symptom codes (e.g., hypertensive cardiomyopathy, fibromyalgia, irritable bowel syndrome). Traditional rules-based queries for the primary ICD code miss up to 80% of undiagnosed or pre-treatment candidate patients.

### 3. Physician Disconnect
Because rare disease patients see multiple specialists (cardiologists, neurologists, nephrologists, rheumatologists) over several years, the physician ultimately in a position to initiate therapy may not be the one who first recorded the symptom. Traditional targeting cannot connect multi-specialist referral chains.

---

## 3. Mapping to the Trinity Life Sciences Case Study

This project directly operationalizes the methodology and achievements outlined in the [Trinity Life Sciences Case Study](https://trinitylifesciences.com/resources/improving-targeting-precision-and-field-force-direction-through-aiml-based-patient-finding/):

| Case Study Dimension | Trinity Case Study Result | `PatientFindingAgent` Implementation |
| :--- | :--- | :--- |
| **HCP Universe Compression** | Narrowed HCP focus from **>25,000 HCPs to ~1,000 high-priority HCPs** | Calibrated machine learning prioritization filters the top 4% of HCPs with highest candidate density. |
| **Speed to Deployment** | Designed, trained, and deployed models for **3 indications in 8 weeks** | Modular, configuration-driven micro-agent architecture with pre-built feature engineering pipelines. |
| **Learning from On-Therapy Cohorts** | Trained on longitudinal claims and EMR data from diagnosed/treated patients | Supervised and semi-supervised classifiers trained on on-therapy proxy markers and lookalike journey vectors. |
| **Clinically On-Label Focus** | Focused on on-label candidates, not broad disease buckets | Diagnostic criteria rules, contraindication filters, and lab threshold proxies embedded in feature definitions. |
| **Field Force Integration** | Delivered push alerts into CRM and supported pull-based call planning | Automated Veeva/Salesforce CRM alert generation with structured Next Best Action (NBA) payloads. |
| **Medical Collaboration** | Medical directors refined feature definitions and validated clinical logic | Human-in-the-loop clinical parameter tuning and explainability review workflows. |
| **Rep Feedback Loop** | Field reps provided ground-truth feedback on alert utility | Bi-directional CRM feedback ingestion agent for real-time model recalibration and monitoring. |

---

## 4. Business & Commercial Value Creation

### A. Field Force Efficiency & Target Precision
- **4x to 8x Increase in Conversion**: Field representatives engage physicians who actually manage patients exhibiting differential diagnostic markers.
- **Optimized Call Planning**: Reduces wasted drive time and low-yield detailing visits by concentrating field capacity on top-decile candidate-dense territories.
- **Inside Sales & Hybrid Rep Direction**: Inside teams can conduct digital educational outreach to Tier 2 targets while field teams handle in-person Tier 1 accounts.

### B. Accelerated Time to Peak Sales
- **Rapid Post-Launch Traction**: Pinpoints active patient-managing HCPs within weeks of commercial availability rather than waiting 12–18 months for claims volume maturation.
- **Reduced Patient Drop-Off**: Intercepts patients earlier in their diagnostic pathway, preventing treatment discontinuation or misdirected therapies.

### C. Patient Access & Diagnostic Odyssey Reduction
- **Shortened Time to Diagnosis**: Facilitates timely disease education for community physicians, shortening patient diagnostic odysseys by 12–24 months.
- **Equitable Access**: Detects candidate patients outside top academic medical centers, ensuring community health systems receive appropriate clinical awareness.

---

## 5. Executive Return on Investment (ROI) & KPIs

For a commercial rare disease brand with an annual net price of $250,000 to $400,000 per patient per year (PPPY):

```
+----------------------------------------------------------------------------------------------------+
|                                    Illustrative Financial ROI Model                                |
+----------------------------------------------------------------------------------------------------+
| Target Universe: 25,000 HCPs | Field Reps: 40 | Average Annual Cost per Rep: $350,000              |
|                                                                                                    |
| Baseline Scenario (Traditional Deciling):                                                          |
| - Total Field Calls / Year: 48,000                                                                 |
| - Candidate Patient Discovery Rate: 0.8% per call                                                  |
| - Discovered Eligible Patients: ~38 patients                                                       |
|                                                                                                    |
| PatientFindingAgent Scenario:                                                                      |
| - Focused Target Universe: 1,200 High-Probability HCPs                                             |
| - Total Field Calls / Year: 28,000 (Higher frequency on high-priority accounts)                    |
| - Candidate Patient Discovery Rate: 4.2% per call                                                  |
| - Discovered Eligible Patients: ~117 patients (+79 incremental patients identified)                |
|                                                                                                    |
| Net Commercial Value:                                                                              |
| - Incremental Annual Revenue (79 patients @ $300k PPPY): $23,700,000                               |
| - Cost of Solution Development & Operations: ~$650,000                                             |
| - First-Year Commercial ROI: > 35x                                                                 |
+----------------------------------------------------------------------------------------------------+
```

### Core Executive KPIs

| Category | Metric | Baseline Target | Agent-Enabled Target |
| :--- | :--- | :--- | :--- |
| **Precision** | Positive Predictive Value (PPV) of HCP Alerts | 2.5% | 18% – 28% |
| **Field Engagement** | Rep Alert Acceptance / Action Rate | 15% | > 70% |
| **Reach** | Target Universe Size | 25,000 HCPs | ~1,000–1,200 HCPs |
| **Speed to Value** | Deployment Timeframe | 6–9 months | 8 weeks |
| **Access** | Average Patient Diagnostic Delay | 5.2 years | 3.1 years |
