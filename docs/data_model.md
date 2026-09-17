# Data Model Specification & Synthetic Data Dictionary

## 1. Overview & Privacy Principles

The data architecture of `PatientFindingAgent` is built on strict **Commercial Data Minimization** and **HIPAA Safe Harbor De-identification** standards. 

Key Data Principles:
- **Zero Direct Identifiers**: No patient names, Social Security Numbers, phone numbers, email addresses, or exact street addresses are ingested or stored.
- **Synthetically Modeled Events**: In non-production environments, all patient and HCP entities are synthetically generated to reflect real-world clinical and commercial distributions.
- **HCP-Centric Commercial Outputs**: While internal models compute signals across longitudinal de-identified patient journeys, all outputs generated for field consumption are aggregated strictly to the **HCP/Territory level**.

---

## 2. Entity-Relationship Model (ERD)

```mermaid
erDiagram
    TERRITORY ||--o{ HCP_PROFILE : contains
    TERRITORY ||--o{ CRM_ACTIVITY : records
    HCP_PROFILE ||--o{ PATIENT_EVENT : renders_service
    HCP_PROFILE ||--o{ HCP_PATIENT_SIGNAL : aggregates
    HCP_PROFILE ||--o{ ALERT : triggers
    HCP_PROFILE ||--o{ CRM_ACTIVITY : receives
    PATIENT_PROFILE ||--o{ PATIENT_EVENT : experiences
    PATIENT_PROFILE ||--o{ HCP_PATIENT_SIGNAL : links
    ALERT ||--o{ FEEDBACK_EVENT : generates

    TERRITORY {
        string territory_id PK
        string territory_name
        string region
        string assigned_rep_id
        string assigned_rep_name
    }

    HCP_PROFILE {
        string hcp_id PK
        string full_name
        string specialty
        string sub_specialty
        string affiliated_institution
        string territory_id FK
        int historical_rx_decile
        string address_state
        string address_zip3
        boolean is_active_target
    }

    PATIENT_PROFILE {
        string patient_synthetic_id PK
        int age_bracket_lower
        int age_bracket_upper
        string gender_proxy
        string state_proxy
        boolean is_on_therapy_proxy
        string initial_symptom_date
    }

    PATIENT_EVENT {
        string event_id PK
        string patient_synthetic_id FK
        string hcp_id FK
        string event_type
        string code_system
        string code_value
        string code_description
        date event_date
        int days_from_index
    }

    HCP_PATIENT_SIGNAL {
        string signal_id PK
        string hcp_id FK
        int total_associated_candidates
        float avg_symptom_cluster_density
        float referral_velocity_score
        float refractory_hf_ratio
        date last_signal_date
    }

    ALERT {
        string alert_id PK
        string hcp_id FK
        string territory_id FK
        string priority_tier
        float candidate_probability_score
        string confidence_level
        string explanation_summary
        string recommended_action
        string channel
        string review_status
        datetime created_at
        datetime expires_at
    }

    CRM_ACTIVITY {
        string activity_id PK
        string hcp_id FK
        string rep_id
        string territory_id FK
        string interaction_type
        string detail_topic
        date interaction_date
        string rep_sentiment
    }

    FEEDBACK_EVENT {
        string feedback_id PK
        string alert_id FK
        string hcp_id FK
        string rep_id
        string outcome_category
        string notes
        datetime submitted_at
    }
```

---

## 3. Detailed Entity Schemas & Data Dictionaries

### 3.1. `PatientEvent`
Longitudinal record of clinical events (diagnoses, procedures, prescriptions, lab proxies, and specialist consultations).

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `event_id` | String (UUID) | No | Unique synthetic event identifier | `"EVT-1092834"` |
| `patient_synthetic_id` | String | No | De-identified synthetic patient ID | `"SYN-PT-88319"` |
| `hcp_id` | String | No | Servicing HCP identifier | `"HCP-4402"` |
| `event_type` | Enum | No | Category: `DIAGNOSIS`, `PROCEDURE`, `PRESCRIPTION`, `LAB_PROXY`, `REFERRAL` | `"DIAGNOSIS"` |
| `code_system` | String | No | Coding standard: `ICD10`, `CPT`, `NDC`, `LOINC` | `"ICD10"` |
| `code_value` | String | No | Clinical code | `"I42.0"` |
| `code_description` | String | No | Plain-text description of code | `"Dilated cardiomyopathy"` |
| `event_date` | Date (YYYY-MM-DD) | No | Date of clinical service occurrence | `"2025-06-14"` |
| `days_from_index` | Integer | Yes | Relative timeline offset (days) | `342` |

### 3.2. `PatientProfile`
High-level synthetic demographic and cohort proxy data for patients.

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `patient_synthetic_id` | String | No | Primary Key | `"SYN-PT-88319"` |
| `age_bracket` | String | No | Coarse age band (Safe Harbor compliant) | `"55-64"` |
| `gender_proxy` | String | No | Biological sex proxy (`M`, `F`, `UNKNOWN`) | `"M"` |
| `state_proxy` | String (2-char) | No | State abbreviation | `"MA"` |
| `is_on_therapy_proxy` | Boolean | No | Ground-truth training label proxy | `true` |
| `first_symptom_date` | Date | Yes | Earliest recorded symptom onset date | `"2023-01-10"` |

### 3.3. `HCPProfile`
Master record of Healthcare Providers within the commercial territory universe.

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `hcp_id` | String | No | Primary Key (Synthetic NPI proxy) | `"HCP-8492"` |
| `full_name` | String | No | Physician Name | `"Dr. Eleanor Vance, MD"` |
| `specialty` | String | No | Primary specialty | `"Cardiology"` |
| `sub_specialty` | String | Yes | Sub-specialization | `"Heart Failure & Transplantation"` |
| `affiliated_institution` | String | Yes | Primary hospital or clinical affiliation | `"Metro Health Medical Center"` |
| `territory_id` | String | No | Foreign Key to Territory | `"TERR-NE-04"` |
| `historical_rx_decile` | Integer (1-10) | Yes | Traditional volume decile | `4` |
| `address_state` | String (2-char) | No | State | `"MA"` |
| `address_zip3` | String (3-digit) | No | 3-digit Zip Code prefix | `"021"` |
| `is_active_target` | Boolean | No | Commercial target active status | `true` |

### 3.4. `HCPPatientSignal`
Aggregated feature store representation summarizing patient concentration and trajectory vectors per HCP.

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `signal_id` | String | No | Primary Key | `"SIG-8492-202609"` |
| `hcp_id` | String | No | Foreign Key to HCPProfile | `"HCP-8492"` |
| `total_candidate_patients` | Integer | No | Count of linked patients with precursor clusters | `7` |
| `symptom_cluster_density` | Float | No | Co-occurrence rate of target multi-symptom signals | `0.742` |
| `referral_velocity_to_coe` | Float | No | Relative rate of outward referral to regional CoEs | `3.2` |
| `refractory_treatment_ratio` | Float | No | Ratio of patients failing standard therapy lines | `0.428` |
| `median_diagnostic_delay_days` | Float | Yes | Median days between first symptom and specialist link | `610.5` |
| `last_signal_update` | Date | No | Timestamp of feature computation | `"2026-09-15"` |

### 3.5. `Alert`
Commercial field alerts dispatched to CRM or retrieved during territory planning.

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `alert_id` | String | No | Primary Key | `"ALT-20260918-8492"` |
| `hcp_id` | String | No | Foreign Key to HCPProfile | `"HCP-8492"` |
| `territory_id` | String | No | Foreign Key to Territory | `"TERR-NE-04"` |
| `priority_tier` | Enum | No | `HIGH`, `MEDIUM`, `LOW`, `MONITOR` | `"HIGH"` |
| `candidate_probability_score` | Float ($[0,1]$) | No | Calibrated ML probability score | `0.892` |
| `confidence_level` | Enum | No | `HIGH`, `MEDIUM`, `LOW` | `"HIGH"` |
| `explanation_summary` | String | No | Plain-text rationale of contributing factors | `"High LVH + neuropathy cluster co-occurrence..."` |
| `recommended_action` | String | No | Suggested compliant field intervention | `"Schedule in-person educational detailing..."` |
| `channel` | Enum | No | `CRM_PUSH_ALERT`, `CALL_PLAN_PULL`, `INSIDE_SALES` | `"CRM_PUSH_ALERT"` |
| `review_status` | Enum | No | `PENDING_REP_REVIEW`, `ACCEPTED`, `DISMISSED`, `EXECUTED` | `"PENDING_REP_REVIEW"` |
| `created_at` | DateTime | No | Creation timestamp | `"2026-09-18T09:30:00Z"` |
| `expires_at` | DateTime | No | Expiration timestamp (e.g., 30 days) | `"2026-10-18T09:30:00Z"` |

### 3.6. `FeedbackEvent`
Rep-submitted validation and outcome tracking records.

| Column Name | Data Type | Nullable | Description | Example Value |
| :--- | :--- | :--- | :--- | :--- |
| `feedback_id` | String | No | Primary Key | `"FBD-991204"` |
| `alert_id` | String | No | Foreign Key to Alert | `"ALT-20260918-8492"` |
| `hcp_id` | String | No | Foreign Key to HCPProfile | `"HCP-8492"` |
| `rep_id` | String | No | Field Rep Identifier | `"REP-104"` |
| `outcome_category` | Enum | No | `CONFIRMED_PROXY_MATCH`, `FALSE_POSITIVE`, `NEEDS_MORE_EVIDENCE`, `ALREADY_ENGAGED` | `"CONFIRMED_PROXY_MATCH"` |
| `notes` | String | Yes | Optional rep field observations | `"Physician confirmed two patients matching profile."` |
| `submitted_at` | DateTime | No | Submission timestamp | `"2026-09-20T14:15:22Z"` |
