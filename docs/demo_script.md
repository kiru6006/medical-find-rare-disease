# Interactive Demonstration Script: `PatientFindingAgent`

## 1. Demo Overview & Scenario Setup

### Scenario Description
You are demonstrating the **`PatientFindingAgent`** to a joint committee of **Commercial Sales Directors, Data Science Leads, and Compliance Officers** for a newly launched rare cardiovascular therapeutic (e.g., transthyretin amyloid cardiomyopathy / ATTR-CM).

- **Baseline Challenge**: Commercial operations currently has a static call plan of **25,000 cardiologists and internists** with low conversion.
- **Objective**: Demonstrate how `PatientFindingAgent` ingests synthetic longitudinal claims, identifies the top **~1,000 high-priority targets**, generates explainable CRM alerts with Next Best Actions, and visualizes everything through the **Commercial Intelligence Web Portal**.

---

## 2. Step-by-Step Demonstration Flow

```
+----------------------------------------------------------------------------------------------------+
|                                      Demonstration Sequence Flow                                   |
+----------------------------------------------------------------------------------------------------+
| Step 1: Launch Web Application & Synthetic Pipeline (`http://127.0.0.1:8000/`)                     |
| Step 2: Executive Dashboard & Target Compression Funnel (25,000 -> 1,042 HCPs)                     |
| Step 3: Territory Call Planning & Priority Filtering Grid                                          |
| Step 4: Explainable HCP 360 Drawer with TreeSHAP Feature Attribution Waterfall                     |
| Step 5: Next Best Action & Simulated CRM Push Dispatch                                             |
| Step 6: Field Rep Feedback Submission & Real-Time Rolling PPV Recalibration                        |
| Step 7: Zero-PHI & Non-Diagnostic Compliance Audit Trail Inspector                                 |
| Step 8: Live CLI Pipeline Demo Execution (`python -m patient_finding_agent.main --demo`)            |
+----------------------------------------------------------------------------------------------------+
```

---

## 3. Detailed Step-by-Step Talking & Action Script

### Step 1: Open the Commercial Intelligence Web Portal
- **Speaker Action**: Open browser to `http://127.0.0.1:8000/`.
- **Talking Point**:
  > *"Welcome to the PatientFindingAgent Commercial Intelligence Portal. This application translates complex machine learning on longitudinal patient journeys into actionable, explainable field direction for our commercial teams—operating under strict non-diagnostic and zero-PHI governance."*

### Step 2: Executive Dashboard & Target Compression
- **Speaker Action**: Point to the 4 KPI cards and the Target Compression Funnel.
- **Talking Point**:
  > *"Notice our Executive KPIs: Out of a 25,000 HCP universe, our multi-agent pipeline has identified 3,750 physicians exhibiting differential precursor symptom clusters, compressing our high-priority calling list to 1,042 top accounts. That represents a 6.8x model lift over traditional volume deciling."*

### Step 3: Territory Call Planning Grid
- **Speaker Action**: Click the **"Territory Call Planner"** tab. Select territory `TERR-SO-27` from the dropdown.
- **Talking Point**:
  > *"On Monday morning, a territory manager or inside sales representative opens this grid. Instead of navigating a static spreadsheet of 300 names, they see their territory's top targets ranked by calibrated candidate probability with recommended field interventions."*

### Step 4: Explainable HCP 360 Drawer & TreeSHAP Waterfall
- **Speaker Action**: Click **"Explore 360"** on Dr. Charles Davis (`HCP-00033`).
- **Talking Point**:
  > *"Commercial reps often distrust black-box algorithms. When we open Dr. Davis's HCP 360 dossier, the Explanation Agent uses TreeSHAP to visualize the exact feature drivers: a surge in outward referrals to regional amyloidosis centers (+7.42), unexplained heart failure and neuropathy co-occurrence (+7.35), and refractory treatment escalation (+1.85). The narrative translates these mathematical signals into plain clinical English."*

### Step 5: Next Best Action & CRM Dispatch
- **Speaker Action**: Review the Next Best Action card and click **"🚀 Dispatch Push Alert to Veeva CRM"**.
- **Talking Point**:
  > *"The Next Best Action engine matches Dr. Davis's academic profile to a medical liaison outreach recommendation, pre-attaching approved consensus monographs and testing locator cards. Clicking dispatch pushes this alert directly into the Veeva CRM task inbox."*

### Step 6: Field Rep Feedback & Rolling PPV Calibration
- **Speaker Action**: Click **"Log Feedback"** on a target row, select **"✅ Confirmed Candidates"**, and click **"Submit Feedback"**.
- **Talking Point**:
  > *"When the field rep completes their detailing call, they record structured feedback. Notice how our rolling Positive Predictive Value immediately recalibrates on the dashboard. If an account is marked as a false positive, our system automatically initiates a 90-day cooldown."*

### Step 7: Governance & Compliance Audit Inspector
- **Speaker Action**: Click the **"Compliance & Audit"** tab.
- **Talking Point**:
  > *"Every single generated alert and feedback transaction passes through our automated Governance Guardrail. It certifies 100% HIPAA Safe Harbor compliance with zero PHI and ensures non-diagnostic phrasing before any payload is released."*

### Step 8: CLI Demonstration Mode
- **Speaker Action**: Run in terminal:
  ```bash
  python -m patient_finding_agent.main --demo
  ```
- **Talking Point**:
  > *"Our entire pipeline can also run in high-throughput headless batch mode, processing 25,000 HCPs and 67,000 longitudinal events in under 2 seconds."*

---

## 4. Closing Value Summary

> *"In summary, `PatientFindingAgent` bridges advanced predictive life sciences data science with front-line commercial execution. By narrowing 25,000 HCPs to ~1,000 high-yield targets with explainable CRM alerts, biopharma commercial teams can accelerate time to peak sales, maximize field efficiency, and help undiagnosed rare disease patients access life-changing therapies years earlier."*
