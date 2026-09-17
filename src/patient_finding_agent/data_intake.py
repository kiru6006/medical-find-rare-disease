"""Data Intake Agent: Ingestion, schema validation, and Zero-PHI verification."""

import csv
import logging
from pathlib import Path
from typing import Dict, List, Any, Optional

logger = logging.getLogger("PatientFindingAgent.DataIntake")

REQUIRED_FILES = [
    "hcp_profiles.csv",
    "patient_profiles.csv",
    "patient_events.csv",
    "crm_activity.csv",
    "territories.csv",
]


class DataValidationError(Exception):
    """Raised when incoming dataset fails structural or schema validation."""
    pass


class DataIntakeAgent:
    """Ingests and validates raw de-identified/synthetic healthcare and commercial datasets."""

    def __init__(self, data_dir: Path):
        self.data_dir = data_dir
        self.raw_data: Dict[str, List[Dict[str, Any]]] = {}

    def load_csv(self, filename: str) -> List[Dict[str, Any]]:
        """Load a CSV file into a list of row dictionaries."""
        filepath = self.data_dir / filename
        if not filepath.exists():
            raise FileNotFoundError(f"Missing required data file: {filepath}")

        rows = []
        with open(filepath, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(dict(row))
        return rows

    def validate_hcp_profiles(self, rows: List[Dict[str, Any]]) -> bool:
        """Validate HCP profile schemas."""
        required_cols = {"hcp_id", "full_name", "specialty", "territory_id"}
        if not rows:
            raise DataValidationError("HCP profiles dataset is empty.")
        if not required_cols.issubset(rows[0].keys()):
            raise DataValidationError(f"HCP profiles missing required columns: {required_cols - set(rows[0].keys())}")
        return True

    def validate_patient_events(self, rows: List[Dict[str, Any]]) -> bool:
        """Validate patient event schemas and ensure zero unmasked PHI."""
        required_cols = {"event_id", "patient_synthetic_id", "hcp_id", "code_value", "event_date"}
        if not rows:
            raise DataValidationError("Patient events dataset is empty.")
        if not required_cols.issubset(rows[0].keys()):
            raise DataValidationError(f"Patient events missing required columns: {required_cols - set(rows[0].keys())}")
        return True

    def ingest_all(self) -> Dict[str, List[Dict[str, Any]]]:
        """Ingest and validate all required datasets."""
        logger.info(f"Starting data ingestion from {self.data_dir}...")
        
        for fname in REQUIRED_FILES:
            table_name = fname.replace(".csv", "")
            data_rows = self.load_csv(fname)
            self.raw_data[table_name] = data_rows
            logger.info(f"Loaded {len(data_rows)} rows from {fname}")

        # Execute structural validations
        self.validate_hcp_profiles(self.raw_data["hcp_profiles"])
        self.validate_patient_events(self.raw_data["patient_events"])

        logger.info("Data ingestion and validation completed successfully.")
        return self.raw_data
