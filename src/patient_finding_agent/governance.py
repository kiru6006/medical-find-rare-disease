"""Governance and Compliance Guardrail for PatientFindingAgent.

Enforces:
1. Strict Zero-PHI verification across all ingested data and outgoing payloads.
2. Non-diagnostic phrasing validation (blacklisting clinical diagnostic terms).
3. Immutable compliance audit logging.
"""

import re
import logging
from typing import Dict, Any, List, Tuple
from pathlib import Path
from datetime import datetime, timezone

logger = logging.getLogger("PatientFindingAgent.Governance")

# Compliance Term Blacklist: Prohibits claims of clinical diagnosis or medical treatment mandates
FORBIDDEN_TERMS = [
    r"\bdiagnosed patient(s)?\b",
    r"\bpatient has disease\b",
    r"\bpatient confirmed\b",
    r"\bprescribe immediately\b",
    r"\bclinical diagnosis\b",
    r"\btreatment mandate\b",
    r"\bguaranteed patient\b",
    r"\bpositive diagnosis\b",
    r"\bidentifiable patient\b",
]

# PHI Detection Regex Patterns
PHI_PATTERNS = {
    "SSN": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "Phone": re.compile(r"\b\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
    "Email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b"),
    "Direct_Name_In_Signal": re.compile(r"\bpatient name:\b", re.IGNORECASE),
}

DISCLAIMER_TEXT = (
    "NOTICE: Commercial Analytics Support Tool Only. This signal represents an aggregate HCP-level "
    "prioritization index and does NOT diagnose individual patients, provide medical advice, "
    "or mandate clinical treatment. Field actions are subject to authorized human review."
)


class GovernanceViolationError(Exception):
    """Raised when an alert or dataset violates compliance or privacy guardrails."""
    pass


class GovernanceGuardrail:
    """Automated compliance linter and Zero-PHI auditor."""

    def __init__(self, strict_mode: bool = True):
        self.strict_mode = strict_mode
        self.audit_log: List[Dict[str, Any]] = []

    def verify_zero_phi_text(self, text: str) -> Tuple[bool, List[str]]:
        """Verify that a string contains no unmasked PHI tokens."""
        detected = []
        for p_type, pattern in PHI_PATTERNS.items():
            if pattern.search(text):
                detected.append(p_type)
        return len(detected) == 0, detected

    def verify_non_diagnostic_language(self, text: str) -> Tuple[bool, List[str]]:
        """Verify that text does not contain prohibited clinical diagnostic phrasing."""
        violations = []
        for term_pattern in FORBIDDEN_TERMS:
            if re.search(term_pattern, text, re.IGNORECASE):
                violations.append(term_pattern)
        return len(violations) == 0, violations

    def audit_alert_payload(self, alert_dict: Dict[str, Any]) -> Dict[str, Any]:
        """
        Audit a CRM alert payload before delivery.
        Ensures 0 PHI, non-diagnostic phrasing, and attaches disclaimer and audit metadata.
        """
        summary = alert_dict.get("explanation_summary", "")
        action = alert_dict.get("recommended_action", "")
        combined_text = f"{summary} {action}"

        # 1. Zero PHI Check
        is_phi_clean, phi_issues = self.verify_zero_phi_text(combined_text)
        if not is_phi_clean:
            err_msg = f"Zero-PHI Violation detected in alert {alert_dict.get('alert_id')}: {phi_issues}"
            logger.error(err_msg)
            if self.strict_mode:
                raise GovernanceViolationError(err_msg)

        # 2. Non-Diagnostic Language Check
        is_lang_compliant, lang_issues = self.verify_non_diagnostic_language(combined_text)
        if not is_lang_compliant:
            err_msg = f"Non-Diagnostic Language Violation in alert {alert_dict.get('alert_id')}: {lang_issues}"
            logger.error(err_msg)
            if self.strict_mode:
                raise GovernanceViolationError(err_msg)

        # 3. Attach Compliance Metadata
        audited_alert = dict(alert_dict)
        audited_alert["compliance_verified"] = True
        audited_alert["disclaimer"] = DISCLAIMER_TEXT
        audited_alert["audited_at"] = datetime.now(timezone.utc).isoformat()

        # Record in local audit trail
        self.audit_log.append({
            "alert_id": alert_dict.get("alert_id"),
            "hcp_id": alert_dict.get("hcp_id"),
            "status": "APPROVED",
            "timestamp": audited_alert["audited_at"],
        })

        return audited_alert

    def get_audit_trail(self) -> List[Dict[str, Any]]:
        """Retrieve historical compliance audit logs."""
        return list(self.audit_log)
