"""Feedback Learning Agent: Ingests rep feedback, tracks PPV, and triggers cooldowns."""

import logging
from datetime import datetime, timezone
from typing import Dict, List, Any, Optional
from patient_finding_agent.schemas import FeedbackSubmission, FeedbackOutcomeCategory

logger = logging.getLogger("PatientFindingAgent.Feedback")


class FeedbackLearningAgent:
    """Manages ground-truth feedback collection, metrics calculation, and HCP cooldowns."""

    def __init__(self):
        self.feedback_events: List[FeedbackSubmission] = []
        self.hcp_cooldowns: Dict[str, datetime] = {}
        self.stats = {
            "total_feedback": 0,
            "confirmed_matches": 0,
            "false_positives": 0,
            "needs_more_evidence": 0,
            "already_engaged": 0,
            "not_relevant": 0,
        }

    def ingest_feedback(self, submission: FeedbackSubmission) -> Dict[str, Any]:
        """Process and record field rep feedback."""
        if not submission.feedback_id:
            submission.feedback_id = f"FBD-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}-{len(self.feedback_events) + 1}"

        self.feedback_events.append(submission)
        self.stats["total_feedback"] += 1

        # Track category counters
        cat = submission.outcome_category
        if cat == FeedbackOutcomeCategory.CONFIRMED_PROXY_MATCH:
            self.stats["confirmed_matches"] += 1
        elif cat == FeedbackOutcomeCategory.FALSE_POSITIVE:
            self.stats["false_positives"] += 1
            # Add HCP to cooldown
            self.hcp_cooldowns[submission.hcp_id] = datetime.now(timezone.utc)
        elif cat == FeedbackOutcomeCategory.NEEDS_MORE_EVIDENCE:
            self.stats["needs_more_evidence"] += 1
        elif cat == FeedbackOutcomeCategory.ALREADY_ENGAGED:
            self.stats["already_engaged"] += 1
        elif cat == FeedbackOutcomeCategory.NOT_RELEVANT:
            self.stats["not_relevant"] += 1
            self.hcp_cooldowns[submission.hcp_id] = datetime.now(timezone.utc)

        logger.info(
            f"Ingested feedback {submission.feedback_id} for HCP {submission.hcp_id}: {cat.value}"
        )

        return {
            "status": "RECORDED",
            "feedback_id": submission.feedback_id,
            "hcp_id": submission.hcp_id,
            "outcome_category": cat.value,
            "rolling_ppv": self.calculate_rolling_ppv(),
        }

    def calculate_rolling_ppv(self) -> float:
        """Calculate rolling Positive Predictive Value (PPV) from field feedback."""
        actioned = self.stats["confirmed_matches"] + self.stats["false_positives"] + self.stats["not_relevant"]
        if actioned == 0:
            return 0.0
        return round(float(self.stats["confirmed_matches"] / actioned), 3)

    def is_hcp_in_cooldown(self, hcp_id: str) -> bool:
        """Check if an HCP is currently in cooldown from negative feedback."""
        return hcp_id in self.hcp_cooldowns

    def get_territory_precision_metrics(self) -> Dict[str, Any]:
        """Summarize feedback metrics across commercial territories."""
        return {
            "summary_stats": dict(self.stats),
            "rolling_ppv": self.calculate_rolling_ppv(),
            "total_hcps_in_cooldown": len(self.hcp_cooldowns),
        }
