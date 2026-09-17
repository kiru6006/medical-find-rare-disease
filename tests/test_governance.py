"""Unit tests for GovernanceGuardrail (Zero-PHI and Non-Diagnostic verification)."""

import pytest
from patient_finding_agent.governance import GovernanceGuardrail, GovernanceViolationError


def test_zero_phi_verification_clean():
    guardrail = GovernanceGuardrail(strict_mode=True)
    clean_text = "Dr. Eleanor Vance manages patients with unexplained left ventricular hypertrophy and neuropathy."
    is_clean, issues = guardrail.verify_zero_phi_text(clean_text)
    assert is_clean is True
    assert len(issues) == 0


def test_zero_phi_verification_ssn_detected():
    guardrail = GovernanceGuardrail(strict_mode=True)
    dirty_text = "Patient SSN is 000-12-3456 presenting with fatigue."
    is_clean, issues = guardrail.verify_zero_phi_text(dirty_text)
    assert is_clean is False
    assert "SSN" in issues


def test_non_diagnostic_language_clean():
    guardrail = GovernanceGuardrail(strict_mode=True)
    clean_text = "High-probability candidate signal based on differential diagnostic proxy patterns."
    is_clean, violations = guardrail.verify_non_diagnostic_language(clean_text)
    assert is_clean is True
    assert len(violations) == 0


def test_non_diagnostic_language_forbidden_term():
    guardrail = GovernanceGuardrail(strict_mode=True)
    bad_text = "This physician has a diagnosed patient with ATTR and must prescribe immediately."
    is_clean, violations = guardrail.verify_non_diagnostic_language(bad_text)
    assert is_clean is False
    assert len(violations) >= 1


def test_audit_alert_payload_success():
    guardrail = GovernanceGuardrail(strict_mode=True)
    payload = {
        "alert_id": "ALT-TEST-001",
        "hcp_id": "HCP-0001",
        "explanation_summary": "Observable symptom cluster proxy indicating possible diagnostic delay.",
        "recommended_action": "Schedule in-person educational detailing on differential diagnosis markers.",
    }
    audited = guardrail.audit_alert_payload(payload)
    assert audited["compliance_verified"] is True
    assert "disclaimer" in audited
    assert len(guardrail.get_audit_trail()) == 1


def test_audit_alert_payload_violation_raises():
    guardrail = GovernanceGuardrail(strict_mode=True)
    bad_payload = {
        "alert_id": "ALT-TEST-002",
        "hcp_id": "HCP-0002",
        "explanation_summary": "Confirmed clinical diagnosis for patient name: John Doe.",
        "recommended_action": "Prescribe immediately.",
    }
    with pytest.raises(GovernanceViolationError):
        guardrail.audit_alert_payload(bad_payload)
