# Interactive Demonstration Script: `PatientFindingAgent`

## 1. Demo Overview & Scenario Setup

### Scenario Description
You are demonstrating the **`PatientFindingAgent`** to a joint committee of **Commercial Sales Directors, Data Science Leads, and Compliance Officers** for a newly launched rare cardiovascular therapeutic (e.g., transthyretin amyloid cardiomyopathy / ATTR-CM).

- **Baseline Challenge**: Commercial operations currently has a static call plan of **25,000 cardiologists and internists** with low conversion.
- **Objective**: Demonstrate how `PatientFindingAgent` ingests synthetic longitudinal claims, identifies the top **~1,000 high-priority targets**, generates explainable CRM alerts with Next Best Actions, and integrates field rep feedback.

---

## 2. Step-by-Step Demonstration Flow

```
+----------------------------------------------------------------------------------------------------+
|                                      Demonstration Sequence Flow                                   |
+----------------------------------------------------------------------------------------------------+
| Step 1: Synthetic Dataset Ingestion & Zero-PHI Validation Check                                    |
| Step 2: Feature Store Generation (Symptom Clusters & Referral Graphs)                              |
| Step 3: Calibrated ML Scoring & Universe Narrowing (25,000 -> 1,000 HCPs)                           |
| Step 4: TreeSHAP Explanation & Plain-English Translation                                           |
| Step 5: Next Best Action & Automated Governance Compliance Audit                                   |
| Step 6: CRM Push Alert Dispatch (Veeva / Salesforce Webhook Simulation)                            |
| Step 7: Rep Pull Call Planning Query                                                               |
| Step 8: Field Rep Feedback Submission & Model Recalibration Loop                                   |
+----------------------------------------------------------------------------------------------------+
```

---

## 3. Detailed Step-by-Step Talking & Action Script

### Step 1: Launch & Ingest Synthetic Data
- **Speaker Action**: Run the synthetic generator and launch data intake.
- **Terminal Command**:
  ```bash
  python data/generate_synthetic_data.py
  python -m patient_finding_agent.main --demo
  ```
- **Talking Point**:
  > *"Notice how the Data Intake Agent instantly executes a Zero-PHI assertion check. It validates 25,000 synthetic HCP profiles and over 150,000 longitudinal claims events, ensuring zero unmasked identifiers enter the pipeline."*

### Step 2: Feature Engineering & Graph Extraction
- **Visual Output**: Feature matrix generation logs showing symptom density and CoE referral velocity features.
- **Talking Point**:
  > *"The Feature Engineering Agent aggregates multi-year patient trajectories into HCP-level features: calculating co-occurrence of unexplained heart failure, neuropathy, and carpal tunnel release, along with outward referral velocity to regional amyloidosis centers."*

### Step 3: Probabilistic Scoring & Funnel Compression
- **Visual Output**: Scored distribution displaying:
  - Total HCPs Scored: `25,000`
  - High-Priority Targets ($P \ge 0.75$): `1,042` (~4.1%)
  - Medium Priority ($0.50 \le P < 0.75$): `2,815`
  - Excluded / Low ($P < 0.50$): `21,143`
- **Talking Point**:
  > *"Here is the core commercial transformation inspired by Trinity's case study: in seconds, we compress 25,000 HCPs down to approximately 1,000 high-priority accounts, focusing commercial field capacity where candidate patients are truly concentrated."*

### Step 4 & 5: Explainability & Governance Compliance Audit
- **Visual Output**:
  ```text
  [GOVERNANCE PASS] Alert ALT-20260918-8492 certified:
  - Zero PHI detected: TRUE
  - Non-diagnostic phrasing verified: TRUE
  - Driver: 'High concentration of unexplained LVH co-occurring with peripheral neuropathy'
  - Recommended Action: 'Schedule in-person educational detailing on differential diagnosis markers'
  ```
- **Talking Point**:
  > *"Field reps don't trust black boxes. The Explanation Agent uses TreeSHAP to explain why Dr. Eleanor Vance was scored highly, and the Next Best Action engine suggests an educational detailing visit. Notice that our automated Governance Guardrail verified that the alert is 100% compliant and non-diagnostic before dispatch."*

### Step 6 & 7: CRM Webhook Push & Rep Call Planning Pull
- **API Call / Display**:
  ```bash
  curl -X GET "http://localhost:8000/alerts/territory/TERR-NE-04"
  ```
- **Talking Point**:
  > *"The territory sales rep opens their CRM on Monday morning and pulls their territory's top targets with one click. They see the exact drivers, recommended materials, and suggested conversation anchors."*

### Step 8: Rep Feedback & Closing the Loop
- **API Call / Display**:
  ```bash
  curl -X POST "http://localhost:8000/feedback" -H "Content-Type: application/json" -d '{
    "alert_id": "ALT-20260918-8492",
    "hcp_id": "HCP-8492",
    "rep_id": "REP-104",
    "outcome_category": "CONFIRMED_PROXY_MATCH",
    "notes": "Physician confirmed 2 patients undergoing differential workup."
  }'
  ```
- **Talking Point**:
  > *"When the rep completes the call, they log structured feedback. This feedback automatically updates our calibration metrics, reinforcing high-performing feature patterns and suppressing false alarms."*

---

## 4. Closing Value Summary

> *"In summary, `PatientFindingAgent` bridges the gap between deep life sciences analytics and field execution. By narrowing 25,000 HCPs to 1,000 high-yield targets with explainable CRM alerts and responsible governance, biopharma commercial teams can accelerate time to peak sales and help undiagnosed rare disease patients access life-changing therapies years earlier."*
