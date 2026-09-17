# Product Requirements Document (PRD): `PatientFindingAgent`

## 1. Document Overview
This document defines the functional and non-functional requirements, user personas, user stories, acceptance criteria, and scope boundaries for the **AIML-Based Rare Disease Patient Finding Agent** (`PatientFindingAgent`).

---

## 2. User Personas

| Persona | Title | Core Goals | Key Pain Points |
| :--- | :--- | :--- | :--- |
| **Persona 1: Field Sales Rep (Alex)** | Rare Disease Territory Manager | Reach HCPs who have active candidate patients; prioritize weekly route planning via the Web Portal / CRM; access concise, actionable rationale before entering a clinic. | Overwhelmed by 300+ targets on static call lists; high rate of "no relevant patients" feedback; lacks clinical context on why an HCP was targeted. |
| **Persona 2: Inside Sales Rep (Maria)** | Digital & Remote Engagement Specialist | Execute high-velocity virtual outreach and deliver tailored medical education packets to Tier 2/3 potential referrers. | Limited bandwidth for phone/email calls; needs prioritized contact lists with pre-calculated confidence levels and specific educational triggers. |
| **Persona 3: Commercial Analytics Lead (David)** | Director of Commercial Data Science | Train, evaluate, and monitor AIML patient-finding models; monitor executive dashboards & target compression funnels; track territory lift and conversion rates. | Data pipeline brittleness; long lead times for retraining; difficulty explaining complex model outputs to commercial brand directors. |
| **Persona 4: Medical Director / MSL Lead (Dr. Rachel)** | Medical Affairs Lead | Ensure that feature definitions reflect true clinical on-label criteria; validate medical rationale; review non-promotional educational materials. | Concern over non-compliant or inaccurate medical claims; requires strict separation between commercial targeting and medical education. |
| **Persona 5: Compliance & Privacy Officer (Siddharth)** | Healthcare Regulatory Counsel | Guarantee strict zero-PHI compliance, HIPAA Safe Harbor adherence, and non-diagnostic legal boundaries across all outputs and UI views. | Regulatory risk if an AI model claims to "diagnose" an individual patient or exposes de-anonymized patient details to field teams. |

---

## 3. Product Scope & Functional Requirements

### 3.1. Module 1: Data Intake & Validation (`DataIntakeAgent`)
- **FR-1.1**: The system MUST ingest de-identified longitudinal patient journey tables (claims, EMR proxies, lab indicators, prescription events, specialist referrals, HCP affiliations, territory mapping, and CRM history).
- **FR-1.2**: The system MUST validate incoming schemas against strict Pydantic contracts, flagging anomalies, null thresholds, and format corruptions.
- **FR-1.3**: The system MUST enforce a **Zero-PHI Validator**, immediately rejecting any dataset containing direct identifiers (e.g., patient names, full SSNs, unmasked phone numbers, direct home addresses).

### 3.2. Module 2: Feature Engineering (`FeatureEngineeringAgent`)
- **FR-2.1**: The system MUST compute longitudinal diagnostic pattern vectors (e.g., frequency of unexplained symptom clusters, multi-specialty visit counts, diagnostic delay intervals).
- **FR-2.2**: The system MUST construct specialist referral graph metrics (e.g., degree centrality, referral velocity to tertiary treatment centers).
- **FR-2.3**: The system MUST aggregate patient-level journey signals to the **HCP level**, generating feature records representing HCP candidate density and historical prescribing behavior.

### 3.3. Module 3: Candidate Scoring (`CandidateScoringAgent`)
- **FR-3.1**: The system MUST score all HCPs in the territory universe using supervised/calibrated machine learning models (LightGBM, XGBoost, or Logistic Regressors).
- **FR-3.2**: The system MUST produce a normalized **Candidate Probability Score** ($[0.0, 1.0]$) and assign HCPs into explicit Priority Tiers (`HIGH`, `MEDIUM`, `LOW`, `MONITOR`).
- **FR-3.3**: The system MUST perform probability calibration (Isotonic Regression) to ensure scores reflect empirical discovery rates.
- **FR-3.4**: The system MUST narrow the overall target universe from 25,000+ HCPs to approximately 1,000 top-priority HCPs.

### 3.4. Module 4: Explainability & Drivers (`ExplanationAgent`)
- **FR-4.1**: The system MUST generate local feature attributions (TreeSHAP) for every scored HCP.
- **FR-4.2**: The system MUST translate top contributing numerical signals into compliant, plain-English summary narratives suitable for field rep comprehension.
- **FR-4.3**: The explanation MUST clearly state the confidence level (`HIGH`, `MEDIUM`, `LOW`) and emphasize required human review.

### 3.5. Module 5: Next Best Action Engine (`NextBestActionAgent`)
- **FR-5.1**: The system MUST recommend compliant, context-aware field interventions (e.g., "Schedule in-person detailing on differential diagnosis", "Deploy digital disease awareness kit", "Route to Medical Affairs for scientific inquiry", "Deprioritize").
- **FR-5.2**: The system MUST take into account recent CRM engagement history (e.g., suppress alert if visited within the last 14 days without new clinical signals).

### 3.6. Module 6: CRM Alert Generation & Web Portal (`CRMAlertAgent` & `static/index.html`)
- **FR-6.1**: The system MUST format alerts into standardized JSON schemas compatible with CRM webhooks (Veeva CRM, Salesforce Health Cloud).
- **FR-6.2**: The system MUST provide an **Interactive Commercial Intelligence Web Portal** rendering Executive Dashboards, Target Compression Funnels, Territory Call Planning Grids, and HCP 360 drawers.

### 3.7. Module 7: Feedback Learning Loop (`FeedbackLearningAgent`)
- **FR-7.1**: The system MUST provide an endpoint and interactive UI modal to ingest field rep feedback (`CONFIRMED_PROXY_MATCH`, `FALSE_POSITIVE`, `NEEDS_MORE_EVIDENCE`, `NOT_RELEVANT`, `ALREADY_ENGAGED`).
- **FR-7.2**: The system MUST track rolling Positive Predictive Value (PPV) and suppress persistent false-positive HCPs via a 90-day cooldown.

### 3.8. Module 8: Governance & Auditability (`GovernanceGuardrail`)
- **FR-8.1**: The system MUST audit every generated alert for non-diagnostic phrasing, blocking words such as "diagnosed patient", "has disease", "prescribe immediately".
- **FR-8.2**: The system MUST maintain an immutable audit trail of all model versions, scoring runs, data hashes, and alert deliveries.

---

## 4. User Stories & Acceptance Criteria

### User Story 1: Field Rep Weekly Call Planning via Web Portal (Alex)
> *As a Territory Sales Rep, I want to open the web portal and filter my territory's top-tier HCPs with visual TreeSHAP drivers and recommended actions, so that I can efficiently plan my weekly route.*

**Acceptance Criteria:**
- Selecting `territory_id` in the UI dropdown returns ranked HCPs sorted by `candidate_probability_score` descending.
- Clicking "Explore 360" opens a drawer displaying exact SHAP attribution progress bars, plain-English drivers, and approved detailing materials.
- No individual patient identities or protected health data are visible in UI or network payloads.

### User Story 2: Real-Time High-Priority CRM Push Alert (Maria)
> *As an Inside Sales Representative, I want to receive real-time push alerts when an HCP exhibits a sudden surge in referral signals, so that I can dispatch digital disease education materials immediately.*

**Acceptance Criteria:**
- New alerts meeting the `HIGH` priority threshold ($\ge 0.75$ probability) are dispatched via CRM push payload.
- Payload includes `alert_id`, `hcp_id`, `specialty`, `recommended_action`, and expiration date.
- Rep can click "Dispatch Push Alert to Veeva CRM" from the Web Portal interface.

### User Story 3: Rep Feedback & Live PPV Recalibration (Alex & David)
> *As a Commercial Analytics Lead, I want reps to log ground-truth feedback in the UI, so that our executive dashboard immediately updates the rolling precision (PPV).*

**Acceptance Criteria:**
- The feedback modal logs feedback with outcome category, rep ID, HCP ID, and optional notes.
- Submitting feedback instantly updates the rolling PPV badge on the Executive Dashboard.
- False positive HCPs are placed into a 90-day cooldown.

---

## 5. Non-Functional Requirements (NFRs)

| NFR Category | Requirement Specification |
| :--- | :--- |
| **Performance & Latency** | Batch scoring of 25,000 HCPs MUST complete in $< 120$ seconds (achieved: **~1.94s**). Single-HCP 360 queries MUST return in $< 100$ ms. |
| **Scalability** | Capable of processing longitudinal claims histories for $> 2,000,000$ patient event rows across multiple therapeutic indications. |
| **Security & Privacy** | Zero-PHI tolerance. All synthetic or de-identified datasets must adhere to HIPAA Safe Harbor de-identification rules. |
| **Reliability & Availability** | FastAPI service designed for 99.9% uptime with automated healthcheck endpoints (`/health`). |
| **Maintainability & Extensibility** | Modular, decoupled agent architecture allowing independent replacement of scoring algorithms, explanation models, or CRM connectors. |
| **Compliance & Auditability** | 100% of generated alerts and feedback events logged with timestamped, immutable audit identifiers. |

---

## 6. Out-of-Scope Items

1. **Individual Patient Clinical Diagnosis**: The agent will NEVER produce diagnostic decisions, clinical guidance, or patient-level medical triage.
2. **Direct Patient Contact**: Field reps and commercial agents will never contact patients directly.
3. **Automated Order/Prescription Writing**: The agent will never initiate prescription orders or insurance prior authorizations.
4. **Live Ingestion of Unmasked Clinical EMR / PHI**: The agent operates exclusively in the commercial de-identified analytics domain.
