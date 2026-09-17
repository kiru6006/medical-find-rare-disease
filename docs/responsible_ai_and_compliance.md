# Responsible AI, Compliance & Governance Framework

## 1. Compliance Charter & Legal Boundary

The **`PatientFindingAgent`** is designed as a **Commercial Targeting and Field Force Direction Support Tool**. It is **strictly NOT a Medical Device, Clinical Decision Support (CDS) tool, or Diagnostic System**.

```
+----------------------------------------------------------------------------------------------------+
|                                    Core Compliance Guardrails                                      |
+----------------------------------------------------------------------------------------------------+
|                                                                                                    |
|  [ NO CLINICAL DIAGNOSIS ]        ---> Never claims an individual patient has a disease.           |
|  [ NO MEDICAL ADVICE ]            ---> Never recommends specific clinical therapies or dosages.    |
|  [ ZERO DIRECT PHI ]              ---> Never ingests, stores, or surfaces patient identities.      |
|  [ HUMAN-IN-THE-LOOP ]            ---> Commercial reps & medical liaisons maintain final judgment. |
|  [ AUTOMATED COMPLIANCE LINTING ] ---> Blocks non-compliant terminology before CRM dispatch.       |
|                                                                                                    |
+----------------------------------------------------------------------------------------------------+
```

---

## 2. HIPAA Safe Harbor & Privacy Architecture

To ensure total privacy preservation and regulatory compliance with the Health Insurance Portability and Accountability Act (HIPAA) Privacy Rule (§ 164.514):

### 2.1. De-Identification Enforcement
All underlying clinical events utilize the **Safe Harbor Method** or **Expert Determination Method**:
1. **Names, SSNs, and IDs**: Completely replaced with synthetic non-reversible hash tokens (`SYN-PT-XXXXX`).
2. **Dates**: Aggregated or relative offsets (`days_from_index`) utilized for feature engineering; exact patient birthdates are transformed into coarse 10-year age bands.
3. **Geographic Units**: Patient locations are truncated to 3-digit Zip codes (where population exceeds 20,000) or state levels.
4. **Zero-PHI Assertion Filter**: Before any dataset is ingested by the `DataIntakeAgent`, a deterministic regex and entity scanner checks for forbidden headers, Social Security patterns, and unmasked identifiers.

---

## 3. Approved-Use Boundaries & Prohibited Actions

| Domain | Allowed Commercial Actions | Prohibited / Out-of-Scope Actions |
| :--- | :--- | :--- |
| **Field Sales Reps** | - Plan geographic routes to prioritized HCP practices.<br>- Deliver approved disease awareness and educational monographs.<br>- Discuss general differential diagnostic workups. | - Asking a physician to confirm or identify specific patient names.<br>- Claiming "Our AI found a patient in your clinic."<br>- Providing patient-specific diagnostic opinions. |
| **Inside Sales Teams** | - Deploy approved digital invitations to educational webinars.<br>- Provide information on authorized laboratory diagnostic testing locator tools. | - Recommending specific patient treatment adjustments over phone or email. |
| **Medical Affairs (MSLs)** | - Engage in reactive, non-promotional scientific exchange upon unsolicited HCP request.<br>- Review disease pathology and clinical trial publications. | - Sharing commercial targeting lists with medical teams or cross-mingling commercial and medical objectives. |
| **Data Science / Analytics** | - Monitor aggregate model calibration, drift, and territory conversion rates. | - Attempting to re-identify patients or merge commercial CRM data with patient-level clinical registries. |

---

## 4. Automated Compliance Linting Engine (`governance.py`)

Every generated alert payload must pass through the automated `GovernanceGuardrail` before being dispatched to the CRM. The linter enforces two strict verification gates:

### Gate 1: Non-Diagnostic Phrase Blacklist
Alert explanations and recommended actions are scanned for prohibited clinical framing:
- ❌ **Prohibited Terms**: `"diagnosed patient"`, `"patient has"`, `"confirmed disease"`, `"prescribe immediately"`, `"clinical diagnosis"`, `"treatment mandate"`.
- ✅ **Approved Terminology**: `"candidate signal"`, `"differential diagnostic pattern"`, `"symptom cluster proxy"`, `"educational detailing recommended"`, `"disease awareness outreach"`.

### Gate 2: Zero-PHI & Attribute Leakage Check
Payloads are checked to ensure no patient-level micro-identifiers (e.g., specific patient IDs, individual dates of birth) are included in the rep-facing CRM payload. Only aggregate HCP-level signals and drivers are permitted.

---

## 5. Bias, Fairness & Equity Monitoring

Rare diseases frequently suffer from systemic underdiagnosis in female and minority populations due to atypical symptom presentation.

### Mitigation Strategies:
1. **Subgroup Performance Audits**:
   - Model accuracy and candidate discovery rates are audited across demographic proxy cohorts (e.g., male-predominant vs. female-predominant symptom clusters).
2. **Community vs. Academic Equity**:
   - Feature weights are normalized to avoid over-indexing exclusively on major urban Academic Medical Centers (AMCs), ensuring rural and community practitioners managing underserved patients are surfaced.
3. **Disparate Impact Ratio (DIR)**:
   - We enforce a disparate impact ratio threshold ($DIR \ge 0.80$) across regional practice types.

---

## 6. Model Risk Management (MRM) & Audit Trail

In compliance with life sciences industry risk frameworks (e.g., SR 11-7 / Good Machine Learning Practice):
1. **Immutable Audit Logging**: Every scoring run logs the exact timestamp, git commit SHA, data file hash, model version tag, and full hyperparameters.
2. **Versioned Model Registry**: All model binaries and calibration curves are registered and tracked in MLflow / artifact storage.
3. **Periodic Human Oversight**: A joint committee of Commercial Analytics, Medical Affairs, and Legal/Compliance reviews alert acceptance rates and feedback quarterly.
