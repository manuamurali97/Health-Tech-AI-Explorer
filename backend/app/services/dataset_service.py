from pathlib import Path
from typing import List

from ..models.schemas import Dataset, HealthcareDomain

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DATASETS_FILE = DATA_DIR / "datasets.json"


def list_domains() -> List[HealthcareDomain]:
    return [
        HealthcareDomain(id="cardiology", name="Cardiology"),
        HealthcareDomain(id="oncology", name="Oncology"),
        HealthcareDomain(id="radiology", name="Radiology"),
        HealthcareDomain(id="primary_care", name="Primary Care"),
        HealthcareDomain(id="mental_health", name="Mental Health"),
    ]


def list_datasets_by_domain(domain_id: str) -> List[Dataset]:
    import json

    if not DATASETS_FILE.exists():
        return []

    with DATASETS_FILE.open("r", encoding="utf-8") as f:
        data = json.load(f)

    datasets = [
        Dataset(**item)
        for item in data
        if item.get("domain_id") == domain_id
    ]
    return datasets

