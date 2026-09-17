"""Configuration loader for PatientFindingAgent."""

from pathlib import Path
from typing import Any, Dict
import yaml
from pydantic_settings import BaseSettings

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
CONFIG_DIR = PROJECT_ROOT / "configs"
DATA_DIR = PROJECT_ROOT / "data" / "synthetic"


class Settings(BaseSettings):
    app_name: str = "PatientFindingAgent"
    app_version: str = "0.1.0"
    environment: str = "development"
    log_level: str = "INFO"
    data_dir: Path = DATA_DIR
    config_dir: Path = CONFIG_DIR

    model_config_path: Path = CONFIG_DIR / "model_config.yaml"
    alert_rules_path: Path = CONFIG_DIR / "alert_rules.yaml"
    compliance_rules_path: Path = CONFIG_DIR / "compliance_rules.yaml"


def load_yaml_config(file_path: Path) -> Dict[str, Any]:
    """Load and parse YAML configuration file."""
    if not file_path.exists():
        return {}
    with open(file_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


settings = Settings()
model_config = load_yaml_config(settings.model_config_path)
alert_rules = load_yaml_config(settings.alert_rules_path)
compliance_rules = load_yaml_config(settings.compliance_rules_path)
