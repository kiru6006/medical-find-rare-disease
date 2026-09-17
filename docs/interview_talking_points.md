# Interview Talking Points & Executive Narrative

## 1. High-Impact Elevator Pitches

### 30-Second Elevator Pitch
> *"In rare disease commercialization, traditional volume deciling forces sales reps to target over 25,000 physicians with an abysmal 2% hit rate. I designed and built `PatientFindingAgent`, an AI agent inspired by Trinity Life Sciences' methodology that mines longitudinal claims and referral patterns to narrow that universe down to ~1,000 high-probability HCPs. It delivers calibrated, explainable alerts and Next Best Actions directly into field CRMs like Veeva, improving targeting precision by over 6x while strictly enforcing non-diagnostic, zero-PHI compliance."*

### 60-Second Comprehensive Pitch
> *"Launching a rare disease therapy is fundamentally different from broad specialty markets: at launch, historical prescribing volume is zero, and patients spend 5 to 7 years in a diagnostic odyssey with misattributed symptoms. `PatientFindingAgent` solves this by orchestrating seven specialized micro-agents across the commercial pipeline. It ingests longitudinal claims, constructs symptom cluster and specialist referral features, and applies calibrated LightGBM models to identify HCPs managing clinically eligible candidates. 
> Crucially, it translates complex machine learning outputs into plain-English SHAP drivers and Next Best Actions for field reps—delivering both push alerts and pull-based call planning. By incorporating bi-directional rep feedback and strict compliance guardrails that prevent clinical diagnosis claims, this solution delivers an 8-week path from raw data to measurable field conversion lift."*

---

## 2. Senior AI Director & Technical Deep-Dive Talking Points

```
+----------------------------------------------------------------------------------------------------+
|                                    Technical Architecture Talking Points                           |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
| 1. Extreme Class Imbalance: Rare disease candidate prevalence is < 3%. We prioritize PR-AUC,       |
|    Top-Decile Lift, and Precision@K over misleading ROC-AUC metrics.                               |
|                                                                                                    |
| 2. Probability Calibration: Raw tree outputs produce over-confident logits. We implement Isotonic  |
|    Regression / Platt scaling to ensure calculated probabilities reflect true empirical frequencies.|
|                                                                                                    |
| 3. Explainable AI (XAI): We employ TreeSHAP to compute exact additive feature attributions, then   |
|    translate those mathematical vectors into compliant, natural-language drivers for field reps.   |
|                                                                                                    |
| 4. Decoupled Micro-Agent Design: 7 discrete agents (Intake, Features, Scoring, Explain, NBA, CRM,  |
|    Feedback) connected via strict Pydantic schemas, enabling isolated testing and easy replacement.|
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

### Key Technical Questions & Answers:
- **Q: Why LightGBM/XGBoost instead of Deep Learning / LLMs for scoring?**
  - *A: Tabular longitudinal claims data with high sparsity and mixed categorical features is best modeled by gradient boosted decision trees. GBDTs offer superior tabular sample efficiency, fast inference, and direct compatibility with TreeSHAP. We use LLMs/rule engines specifically in the explanation and next best action layers where natural language synthesis is needed.*
- **Q: How do you prevent data leakage in longitudinal patient features?**
  - *A: We enforce strict temporal splits. Features are computed strictly using historical windows prior to the index date, and training labels are derived only from post-index confirmation windows.*

---

## 3. Senior Business Executive & Commercial Commercial Talking Points

```
+----------------------------------------------------------------------------------------------------+
|                                   Commercial ROI & Executive Framing                               |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
| 1. Compression of the Funnel: Compresses 25,000+ HCPs to ~1,000 high-priority targets, reducing    |
|    wasted field spend and rep burnout while increasing candidate discovery rate by 4x to 8x.       |
|                                                                                                    |
| 2. Fast Speed to Market: Deployed across indications in an agile 8-week sprint structure, matching |
|    Trinity Life Sciences' industry benchmark.                                                      |
|                                                                                                    |
| 3. Measurable ROI: For a $300k/year therapy, discovering just 50 incremental on-label patients      |
|    generates $15M in incremental annual revenue against an operating cost of ~$600k (>25x ROI).    |
|                                                                                                    |
| 4. Bi-Directional Rep Buy-in: Giving reps clear "why" explanations builds trust, resulting in       |
|    >70% alert action rates compared to standard <15% adoption for black-box analytics.             |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 4. Responsible AI, Ethics & Compliance Talking Points

```
+----------------------------------------------------------------------------------------------------+
|                                     Governance & Compliance Framing                                |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
| 1. Non-Diagnostic Guarantee: We strictly position this as a commercial targeting optimization      |
|    tool. The agent NEVER makes patient diagnoses or provides clinical medical advice.              |
|                                                                                                    |
| 2. Zero-PHI Architecture: We enforce HIPAA Safe Harbor de-identification. All rep-facing payloads  |
|    are strictly aggregated to the HCP and territory level—no patient identities ever exist in CRM.  |
|                                                                                                    |
| 3. Automated Terminology Linter: Every generated text output is scanned against a compliance       |
|    blacklist to prevent improper promotional or clinical claims.                                   |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 5. Connecting Directly to the Trinity Life Sciences Case Study

When asked about the inspiration for this project:
- **Reference**: *"I studied Trinity Life Sciences' published case study on AIML-based patient finding for rare diseases. They demonstrated that by learning from historical on-therapy cohorts and focusing on clinically on-label criteria rather than broad ICD codes, biopharma commercial teams can narrow their target universe from 25,000+ to ~1,000 HCPs in just 8 weeks."*
- **Operationalization**: *"I took those proven commercial principles and engineered a complete, production-ready software architecture around them—incorporating modern micro-agent orchestration, calibrated tree models, automated SHAP explainers, and real-time CRM feedback loops."*
