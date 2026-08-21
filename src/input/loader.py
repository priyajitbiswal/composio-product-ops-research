"""Dataset loader utilities for input apps."""

import json
from pathlib import Path
from typing import Any, Dict, List
import pandas as pd


def load_seed_apps(seed_path: Path = Path("data/raw/apps_seed.json")) -> List[Dict[str, Any]]:
    """Load the canonical 100 apps from JSON or generate if missing."""
    if not seed_path.exists():
        from src.input.seed import generate_seed_datasets
        generate_seed_datasets()

    with open(seed_path, "r", encoding="utf-8") as f:
        return json.load(f)


def load_seed_apps_df(csv_path: Path = Path("src/input/apps.csv")) -> pd.DataFrame:
    """Load the canonical 100 apps as a pandas DataFrame."""
    if not csv_path.exists():
        from src.input.seed import generate_seed_datasets
        generate_seed_datasets()

    return pd.read_csv(csv_path)
