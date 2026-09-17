"""Unit tests for FeatureEngineeringAgent."""

from patient_finding_agent.feature_engineering import FeatureEngineeringAgent


def test_feature_engineering_build_features():
    agent = FeatureEngineeringAgent()
    mock_datasets = {
        "hcp_profiles": [
            {
                "hcp_id": "HCP-0001",
                "full_name": "Dr. Smith",
                "specialty": "Cardiology",
                "territory_id": "TERR-01",
                "historical_rx_decile": 4,
            }
        ],
        "patient_profiles": [
            {
                "patient_synthetic_id": "PT-01",
                "is_on_therapy_proxy": "true",
            }
        ],
        "patient_events": [
            {
                "event_id": "EVT-01",
                "patient_synthetic_id": "PT-01",
                "hcp_id": "HCP-0001",
                "code_value": "I50.9",
                "event_type": "DIAGNOSIS",
                "days_from_index": 10,
            },
            {
                "event_id": "EVT-02",
                "patient_synthetic_id": "PT-01",
                "hcp_id": "HCP-0001",
                "code_value": "G62.9",
                "event_type": "DIAGNOSIS",
                "days_from_index": 45,
            },
            {
                "event_id": "EVT-03",
                "patient_synthetic_id": "PT-01",
                "hcp_id": "HCP-0001",
                "code_value": "G56.0",
                "event_type": "DIAGNOSIS",
                "days_from_index": 90,
            },
        ],
        "crm_activity": [
            {
                "activity_id": "ACT-01",
                "hcp_id": "HCP-0001",
                "interaction_type": "IN_PERSON_DETAIL",
            }
        ],
    }

    features = agent.build_features(mock_datasets)
    assert len(features) == 1
    f = features[0]
    assert f["hcp_id"] == "HCP-0001"
    assert f["feat_symptom_triad_count_36m"] == 1.0
    assert f["feat_recent_crm_touches"] == 1.0
    assert f["_target_label"] == 1
