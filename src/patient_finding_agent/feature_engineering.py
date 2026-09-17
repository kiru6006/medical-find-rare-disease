"""Feature Engineering Agent: Aggregates patient journey trajectories into HCP feature vectors."""

import logging
from collections import defaultdict
from typing import Dict, List, Any

logger = logging.getLogger("PatientFindingAgent.FeatureEngineering")

# Clinical Code Sets for Proxy Feature Extraction
CARDIAC_SYMPTOM_CODES = {"I42.0", "I50.9", "I43", "I35.0"}
NEUROPATHY_CODES = {"G62.9", "G56.0", "M72.0"}
DIAGNOSTIC_PROCEDURE_CODES = {"78803", "93306", "64721"}
ONLABEL_PROXY_CODES = {"Rx-ONLABEL-PROXY"}


class FeatureEngineeringAgent:
    """Extracts longitudinal clinical and commercial features aggregated at HCP level."""

    def __init__(self):
        pass

    def build_features(self, datasets: Dict[str, List[Dict[str, Any]]]) -> List[Dict[str, Any]]:
        """
        Extract tabular HCP features from raw ingested datasets.
        Returns a list of feature dictionaries (one per HCP).
        """
        hcps = datasets.get("hcp_profiles", [])
        events = datasets.get("patient_events", [])
        crm_activity = datasets.get("crm_activity", [])
        patient_profiles = datasets.get("patient_profiles", [])

        logger.info(f"Extracting features across {len(hcps)} HCPs and {len(events)} events...")

        # Map patient on_therapy proxy ground truth labels
        patient_on_therapy_map = {}
        for pt in patient_profiles:
            is_on_tx = str(pt.get("is_on_therapy_proxy", "")).lower() == "true"
            patient_on_therapy_map[pt["patient_synthetic_id"]] = is_on_tx

        # Aggregate events by (HCP, Patient)
        hcp_patient_events = defaultdict(lambda: defaultdict(list))
        for evt in events:
            h_id = evt["hcp_id"]
            p_id = evt["patient_synthetic_id"]
            hcp_patient_events[h_id][p_id].append(evt)

        # Aggregate CRM touches by HCP
        crm_counts = defaultdict(int)
        for crm in crm_activity:
            crm_counts[crm["hcp_id"]] += 1

        feature_rows = []
        for hcp in hcps:
            h_id = hcp["hcp_id"]
            pt_dict = hcp_patient_events.get(h_id, {})

            triad_count = 0
            lvh_neuropathy_matches = 0
            carpal_tunnel_flags = 0
            delay_days_list = []
            specialist_visit_count = 0
            ed_visit_count = 0
            refractory_count = 0
            coe_referrals = 0
            total_pts = len(pt_dict)
            has_positive_label = False

            for p_id, p_events in pt_dict.items():
                codes = {e["code_value"] for e in p_events}
                days = [int(e.get("days_from_index", 0)) for e in p_events if e.get("days_from_index") is not None]

                has_cardiac = bool(codes & CARDIAC_SYMPTOM_CODES)
                has_neuro = bool(codes & NEUROPATHY_CODES)
                has_carpal = "G56.0" in codes or "64721" in codes
                has_pyp = "78803" in codes

                if has_cardiac and has_neuro and has_carpal:
                    triad_count += 1
                if has_cardiac and has_neuro:
                    lvh_neuropathy_matches += 1
                if has_carpal:
                    carpal_tunnel_flags += 1
                if has_pyp:
                    coe_referrals += 1

                if len(days) >= 2:
                    delay_days_list.append(max(days) - min(days))

                specialist_visit_count += len([e for e in p_events if e.get("event_type") == "PROCEDURE"])
                ed_visit_count += 1 if "R53.83" in codes else 0
                refractory_count += len([e for e in p_events if e.get("code_value") in {"Rx-LOOP", "Rx-BB"}])

                if patient_on_therapy_map.get(p_id, False) or (has_cardiac and has_neuro and has_pyp):
                    has_positive_label = True

            median_delay = float(sum(delay_days_list) / max(1, len(delay_days_list))) if delay_days_list else 0.0
            lvh_ratio = float(lvh_neuropathy_matches / max(1, total_pts))
            rx_decile = float(hcp.get("historical_rx_decile", 1))

            feat_vector = {
                "hcp_id": h_id,
                "feat_symptom_triad_count_36m": float(triad_count),
                "feat_lvh_with_neuropathy_ratio": float(lvh_ratio),
                "feat_carpal_tunnel_bilateral_flag": 1.0 if carpal_tunnel_flags >= 2 else 0.0,
                "feat_median_diagnostic_delay_days": float(median_delay),
                "feat_multispecialist_visit_count": float(specialist_visit_count),
                "feat_unexplained_ed_visit_rate": float(ed_visit_count / max(1, total_pts)),
                "feat_refractory_hf_med_rate": float(refractory_count / max(1, total_pts)),
                "feat_treatment_escalation_count": float(min(refractory_count, 5)),
                "feat_coe_referral_velocity": float(coe_referrals * 1.5),
                "feat_outward_specialist_degree": float(len(pt_dict)),
                "feat_hcp_patient_volume_decile": float(rx_decile),
                "feat_recent_crm_touches": float(crm_counts[h_id]),
                "_target_label": 1 if has_positive_label else 0,
            }
            feature_rows.append(feat_vector)

        logger.info(f"Engineered {len(feature_rows)} feature vectors.")
        return feature_rows
