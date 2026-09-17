# Machine Learning & Analytics Approach: `PatientFindingAgent`

## 1. Problem Formulation & Objective

The objective of the **`PatientFindingAgent`** is to rank Healthcare Providers (HCPs) according to their estimated conditional probability $P(Y_i = 1 \mid X_i)$, where:
- $X_i \in \mathbb{R}^D$ is the engineered feature vector summarizing the longitudinal diagnostic trajectories, symptom patterns, and referral behaviors of patients associated with HCP $i$.
- $Y_i \in \{0, 1\}$ is a binary proxy label indicating whether HCP $i$ is currently managing, or likely to encounter in the near-term, at least one clinically on-label candidate patient for the target rare disease therapeutic indication.

```
+----------------------------------------------------------------------------------------------------+
|                                      ML Modeling Pipeline Flow                                     |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ Longitudinal Patient Events ] ---> [ Temporal & Graph Feature Engineering ]                    |
|                                                     |                                              |
|                                                     v                                              |
|                                       [ HCP Aggregated Matrix X ]                                  |
|                                                     |                                              |
|                                                     v                                              |
|                                    [ LightGBM / XGBoost Classifier ]                               |
|                                                     |                                              |
|                                                     v                                              |
|                                   [ Probability Calibration (Isotonic) ]                           |
|                                                     |                                              |
|                                                     v                                              |
|                       +-----------------------------+-----------------------------+                |
|                       |                                                           |                |
|                       v                                                           v                |
|           [ TreeSHAP Attributions ]                               [ Thresholding & Tiers ]         |
|                       |                                                           |                |
|                       +-----------------------------+-----------------------------+                |
|                                                     |                                              |
|                                                     v                                              |
|                                      [ Explainable Alert Generation ]                              |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. Label Engineering via Allowed Synthetic Proxies

In rare disease analytics, true diagnostic ground truth at launch is sparse. We construct training labels using **Composite Clinical Proxy Rules**:

1. **Positive Class ($Y = 1$)**:
   - HCPs who have rendered services to at least one patient who:
     - Initiated on-label therapy during historical reference windows, OR
     - Underwent definitive confirmatory testing (e.g., Pyrophosphate / Technetium-99m PYP scan showing Grade 2/3 cardiac uptake, specific genetic panel mutation, or biopsy confirmation), OR
     - Exhibited the full triad of disease-specific precursor clusters combined with referral to a recognized Center of Excellence (CoE).

2. **Negative / Unlabeled Class ($Y = 0$)**:
   - HCPs in the general specialty pool with comparable patient volume who have zero candidate cluster signals, or
   - HCPs confirmed as false positives through verified field force feedback and medical audit.

---

## 3. Feature Engineering Taxonomy

We extract **five primary feature families** aggregated at the HCP level:

| Feature Family | Specific Features | Clinical / Commercial Rationale |
| :--- | :--- | :--- |
| **1. Symptom Cluster Density** | `feat_symptom_triad_count_36m`<br>`feat_lvh_with_neuropathy_ratio`<br>`feat_carpal_tunnel_bilateral_flag` | Rare diseases manifest as multi-system phenotypes often misattributed to independent isolated conditions. |
| **2. Diagnostic Latency & Trajectory** | `feat_median_diagnostic_delay_days`<br>`feat_multispecialist_visit_count`<br>`feat_unexplained_ed_visit_rate` | Captures the classic "diagnostic odyssey" characterized by recurrent visits without definitive resolution. |
| **3. Therapy Resistance & Switching** | `feat_refractory_hf_med_rate`<br>`feat_treatment_escalation_count`<br>`feat_contraindicated_drug_use` | Patients suffering from progressive rare conditions often fail first-line standard of care (e.g., heart failure drugs worsening amyloid symptoms). |
| **4. Specialist Referral Graph Metrics** | `feat_coe_referral_velocity`<br>`feat_outward_specialist_degree`<br>`feat_tertiary_center_proximity_km` | Identifies community HCPs acting as initial triage points before routing patients to specialized tertiary centers. |
| **5. Practice & Engagement Dynamics** | `feat_hcp_patient_volume_decile`<br>`feat_recent_crm_detailing_touches`<br>`feat_hcp_tenure_years` | Controls for overall practice size and past commercial exposure. |

---

## 4. Model Architectures & Baseline Selection

We benchmark three distinct model families:
1. **Calibrated Gradient Boosted Trees (LightGBM / XGBoost) [Primary Production Model]**:
   - Handles mixed categorical and numerical features.
   - Robust to non-linear feature interactions and high sparsity.
   - Native support for fast TreeSHAP explainability computation.
2. **Regularized Logistic Regression (ElasticNet) [Baseline Benchmark]**:
   - Provides a highly interpretable linear reference standard.
3. **Random Forest Classifier**:
   - Robust ensemble benchmark for feature importance stability comparison.

### Hyperparameter Configuration
```yaml
model_type: "lightgbm"
hyperparameters:
  n_estimators: 300
  learning_rate: 0.03
  max_depth: 5
  num_leaves: 31
  subsample: 0.85
  colsample_bytree: 0.80
  min_child_samples: 20
  class_weight: "balanced"
```

---

## 5. Evaluation Metrics & Performance Benchmarks

Because rare disease candidate incidence is heavily imbalanced ($< 3\%$ positive rate in the 25,000 HCP universe), standard ROC-AUC is misleading. We evaluate models using **Precision-Recall and Ranking Metrics**:

```
+----------------------------------------------------------------------------------------------------+
|                                    Target Evaluation Metrics                                       |
+----------------------------------------------------------------------------------------------------+
| Metric                     | Formula / Definition                      | Production Target Benchmark|
|----------------------------+-------------------------------------------+----------------------------|
| PR-AUC                     | Area Under Precision-Recall Curve         | >= 0.65 (vs. 0.03 Baseline)|
| Top-Decile Lift            | Precision in Top 10% / Base Prevalence    | >= 6.5x                    |
| Precision @ Top 1,000 HCPs | Positive Predictive Value in Top 1k Targets| >= 24.0%                   |
| Recall @ Top 1,000 HCPs    | Fraction of all positive candidates caught| >= 72.0%                   |
| Brier Score                | Mean Squared Error of Probabilities       | <= 0.08                    |
| Expected Calibration Error | Weighted difference between prob & outcome| <= 0.04                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 6. Probability Calibration

Raw tree-based model outputs often produce uncalibrated probabilities skewed toward extreme values. We apply **Isotonic Regression** (or Platt Scaling for smaller sample sizes) using a held-out calibration split:

$$P_{\text{calibrated}} = f_{\text{isotonic}}(\hat{y}_{\text{raw}})$$

A calibrated score ensures that an HCP scored at $0.80$ genuinely represents an $80\%$ empirical probability of candidate patient management, giving field leadership reliable confidence tiers.

---

## 7. Explainability via TreeSHAP

To maintain transparency for field representatives, we apply **SHAP (SHapley Additive exPlanations)** based on cooperative game theory:

$$\hat{y}(x) = \phi_0 + \sum_{j=1}^D \phi_j(x)$$

Where $\phi_0$ is the base expected score and $\phi_j(x)$ is the feature attribution of feature $j$.

For each scored HCP:
1. We extract the top 3 features with highest positive $\phi_j$.
2. The `ExplanationAgent` maps feature tokens to curated clinical driver statements.
3. A synthesized narrative is injected into the CRM payload (e.g., *"Top Driver: Recurrent LVH with concurrent bilateral carpal tunnel release (+34% impact on score)"*).

---

## 8. Drift Monitoring & Retraining Strategy

```
+----------------------------------------------------------------------------------------------------+
|                                   Model Monitoring & Drift Architecture                            |
+----------------------------------------------------------------------------------------------------+
| Weekly Claims Ingestion ---> Population Stability Index (PSI) Calculation                          |
|                                       |                                                            |
|                                       +---> PSI > 0.20? ---> Trigger Alert & Feature Drift Audit   |
|                                                                                                    |
| Monthly Feedback Aggregation ---> Rolling Precision & False Positive Rate (FPR)                    |
|                                       |                                                            |
|                                       +---> FPR > 35%?  ---> Trigger Human Medical Review          |
|                                       |                                                            |
|                                       +---> Scheduled Retraining (Quarterly Model Calibration)     |
+----------------------------------------------------------------------------------------------------+
```

1. **Feature Drift Monitoring**: We calculate the **Population Stability Index (PSI)** on incoming feature distributions. A $PSI \ge 0.20$ triggers automated alerts to the data science team.
2. **Concept Drift & Feedback Monitoring**: Rolling Positive Predictive Value (PPV) is tracked based on field rep validation events.
3. **Retraining Cadence**:
   - **Quarterly**: Full pipeline re-fitting with updated claims and CRM feedback data.
   - **Ad-Hoc**: Triggered if diagnostic coding standards change (e.g., new specific ICD-10 code release) or significant market shifts occur.
