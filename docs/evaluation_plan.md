# Evaluation Plan & Field Pilot Framework: `PatientFindingAgent`

## 1. Multi-Stage Evaluation Architecture

To ensure analytical rigor, commercial efficacy, and compliance integrity, `PatientFindingAgent` is evaluated across **three progressive testing horizons**:

```
+----------------------------------------------------------------------------------------------------+
|                                      Three-Stage Evaluation Horizon                                |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ STAGE 1: Offline ML Backtesting ] ---> Historical claims cross-validation, PR-AUC, Lift, ECE   |
|                                                                                                    |
|  [ STAGE 2: Territory Test/Control Pilot ] ---> 8-week randomized pilot across matched territories |
|                                                                                                    |
|  [ STAGE 3: Production Commercial Monitoring ] ---> Rolling PPV, rep adoption, drift, audit trails |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Stage 1: Offline Model Evaluation & Historical Backtesting

### 2.1. Temporal Cross-Validation Strategy
To prevent lookahead bias, we execute a **Temporal Out-of-Time Backtest**:
- **Training Period**: Months $T_{-36}$ to $T_{-12}$ (Longitudinal patient trajectories).
- **Validation / Calibration Period**: Months $T_{-12}$ to $T_{-6}$.
- **Out-of-Time Test Period**: Months $T_{-6}$ to $T_{0}$.

### 2.2. Quantitative Offline Metrics

| Evaluation Metric | Mathematical Definition | Minimum Acceptance Target | Target Excellence Benchmark |
| :--- | :--- | :--- | :--- |
| **PR-AUC** | $\int_0^1 P(R) dR$ | $\ge 0.55$ | $\ge 0.68$ |
| **Top-Decile Lift** | $\frac{\text{Precision in Top 10\%}}{\text{Baseline Population Prevalence}}$ | $\ge 5.0\times$ | $\ge 7.5\times$ |
| **Precision @ 1,000 HCPs** | $\frac{\text{True Candidate HCPs in Top 1,000}}{\text{1,000 Total Selected}}$ | $\ge 18.0\%$ | $\ge 26.0\%$ |
| **Recall @ 1,000 HCPs** | $\frac{\text{True Candidates in Top 1,000}}{\text{Total True Candidates in Universe}}$ | $\ge 65.0\%$ | $\ge 78.0\%$ |
| **Expected Calibration Error (ECE)** | $\sum_{m=1}^M \frac{|B_m|}{N} |\text{acc}(B_m) - \text{conf}(B_m)|$ | $\le 0.05$ | $\le 0.03$ |
| **Brier Score** | $\frac{1}{N} \sum_{i=1}^N (p_i - y_i)^2$ | $\le 0.09$ | $\le 0.06$ |

---

## 3. Stage 2: Field Pilot Randomized Test/Control Design

To prove causal commercial lift before full nationwide rollout, we design an **8-week Matched-Pair Territory Pilot**:

```
+----------------------------------------------------------------------------------------------------+
|                                    Matched-Pair Territory Pilot Design                             |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  Total Sales Territories: N = 40                                                                   |
|                                                                                                    |
|  Step 1: Baseline Pairing based on:                                                                |
|          - Historical patient volume                                                               |
|          - Geographic density (Urban vs. Rural)                                                    |
|          - Representative tenure & past performance                                                |
|                                                                                                    |
|  Step 2: 1:1 Random Assignment:                                                                    |
|          - Group A: Pilot Territories (N = 20) ---> Receive PatientFindingAgent CRM Push/Pull      |
|          - Group B: Control Territories (N = 20) ---> Continue Traditional Decile Call Planning    |
|                                                                                                    |
|  Step 3: 8-Week Execution & Metric Tracking                                                        |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

### Key Pilot Hypotheses:
- **$H_1$ (Commercial Engagement)**: Pilot territories will achieve $\ge 50\%$ higher detailing conversion on differential diagnosis topics compared to control territories.
- **$H_2$ (Candidate Patient Identification)**: Pilot territories will identify $\ge 3.0\times$ more validated on-label candidate patients per rep than control territories.
- **$H_3$ (Rep Satisfaction)**: Reps utilizing `PatientFindingAgent` will report a Net Promoter Score (NPS) of $\ge +40$ regarding call list relevance.

---

## 4. Stage 3: Operational, Business & Compliance KPIs

```
+----------------------------------------------------------------------------------------------------+
|                                      Executive Monitoring Dashboard                                |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
| [ OPERATIONAL KPIS ]                                                                               |
| - Pipeline Ingestion Duration: < 90 seconds for 25k HCPs                                           |
| - API Availability & Latency: 99.9% uptime, p95 < 85ms                                             |
| - Model PSI (Population Stability Index): < 0.15 (Stable)                                          |
|                                                                                                    |
| [ COMMERCIAL BUSINESS KPIS ]                                                                       |
| - Alert Action Rate (Accepted / Total Pushed): Target > 70%                                        |
| - Positive Validation Rate (Confirmed / Actioned): Target > 25%                                    |
| - Time to First Engagement: Median < 8 business days                                               |
| - Territory Revenue Lift vs. Matched Control: Target +18% to +35%                                  |
|                                                                                                    |
| [ COMPLIANCE & RESPONSIBLE AI KPIS ]                                                               |
| - Zero-PHI Breaches: 0.00% (Strict Zero Tolerance)                                                |
| - Non-Diagnostic Phrasing Violation Rate: 0.00%                                                    |
| - Disparate Impact Ratio across Practice Settings: >= 0.82                                         |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 5. False Positive Review & Model Recalibration Protocol

1. **Threshold for Triggering Review**: If a specific territory or specialty exhibits a rolling false positive rate $> 35\%$ over 30 days.
2. **Medical & Analytics Joint Triage**:
   - Data science re-evaluates feature attribution weights.
   - Medical director reviews if diagnostic coding shifts occurred (e.g., miscoding of mimic conditions).
3. **Automated Cooldown / Suppression**:
   - HCPs confirmed as false positives are automatically placed on a 90-day cooldown where push alerts are suppressed.
