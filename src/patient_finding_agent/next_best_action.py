"""Next Best Action Agent: Context-aware field engagement recommendation engine."""

import logging
from typing import Dict, Any, List
from patient_finding_agent.schemas import (
    PriorityTier,
    AlertChannel,
    NextBestAction,
)

logger = logging.getLogger("PatientFindingAgent.NextBestAction")


class NextBestActionAgent:
    """Recommends compliant field actions based on priority, specialty, and CRM history."""

    def __init__(self, rules_config: Dict[str, Any] = None):
        self.rules_config = rules_config or {}

    def determine_action(
        self,
        hcp_profile: Dict[str, Any],
        priority_tier: PriorityTier,
        probability: float,
        recent_crm_touches: int = 0,
    ) -> NextBestAction:
        """Evaluate business rules and return the optimal Next Best Action."""
        specialty = hcp_profile.get("specialty", "")
        institution = hcp_profile.get("affiliated_institution", "")
        is_academic = "Center of Excellence" in institution or "University" in institution

        if priority_tier == PriorityTier.HIGH:
            if is_academic:
                return NextBestAction(
                    action_code="NBA_ACADEMIC_COE_EXCHANGE",
                    action_title="Coordinate Medical Affairs / MSL Engagement",
                    action_description="Notify Medical Science Liaison for reactive scientific exchange on emerging diagnostic criteria.",
                    suggested_materials=[
                        "MAT-PEER-REVIEWED-ATTR-CONSENSUS.pdf",
                        "MAT-CLINICAL-TRIAL-UPDATE.pdf",
                    ],
                    channel=AlertChannel.CRM_PUSH_ALERT,
                )
            elif recent_crm_touches > 0:
                return NextBestAction(
                    action_code="NBA_DIGITAL_FOLLOWUP",
                    action_title="Deliver Digital Follow-Up Disease Toolkit",
                    action_description="Deliver digital disease awareness packet & diagnostic testing locator to build upon recent discussion.",
                    suggested_materials=[
                        "MAT-DIGITAL-DIAGNOSTIC-TOOLKIT.pdf",
                        "MAT-TESTING-LOCATOR-CARD.pdf",
                    ],
                    channel=AlertChannel.INSIDE_SALES,
                )
            else:
                return NextBestAction(
                    action_code="NBA_DETAIL_DIFFERENTIAL_DX",
                    action_title="Schedule In-Person Educational Detailing",
                    action_description="Schedule in-person educational detailing on differential diagnosis markers; provide disease awareness monograph.",
                    suggested_materials=[
                        "MAT-ATTR-DIFF-DX-2026.pdf",
                        "MAT-TESTING-LOCATOR-CARD.pdf",
                    ],
                    channel=AlertChannel.CRM_PUSH_ALERT,
                )

        elif priority_tier == PriorityTier.MEDIUM:
            return NextBestAction(
                action_code="NBA_INSIDE_SALES_WEBINAR",
                action_title="Inside Sales Virtual Outreach",
                action_description="Inside sales virtual outreach with invitation to regional diagnostic CME webinar.",
                suggested_materials=["MAT-CME-INVITATION-LINK.pdf"],
                channel=AlertChannel.INSIDE_SALES,
            )

        else:
            return NextBestAction(
                action_code="NBA_MONITOR_SIGNALS",
                action_title="Monitor for Clinical Trajectory Changes",
                action_description="Maintain in quarterly monitoring pool. No active commercial outreach recommended.",
                suggested_materials=[],
                channel=AlertChannel.CALL_PLAN_PULL,
            )
