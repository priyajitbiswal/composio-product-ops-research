"""Tests for 100-app dataset validation and integrity invariants."""

import json
from pathlib import Path
from src.validation.models import AppResearchRecord
from src.validation.rules import validate_dataset


def test_final_dataset_completeness_and_invariants():
    final_json_path = Path("data/processed/apps_final.json")
    assert final_json_path.exists(), "Final dataset does not exist"

    with open(final_json_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    assert len(raw_data) == 100, f"Expected 100 apps, got {len(raw_data)}"

    # Check 10 unique categories with 10 apps each
    categories = {}
    for item in raw_data:
        cat = item["category"]
        categories[cat] = categories.get(cat, 0) + 1

    assert len(categories) == 10, f"Expected 10 categories, got {len(categories)}"
    for cat, count in categories.items():
        assert count == 10, f"Category '{cat}' has {count} apps instead of 10"

    # Validate against strict Pydantic models
    records = [AppResearchRecord(**item) for item in raw_data]
    is_valid, issues = validate_dataset(records)

    error_issues = [i for i in issues if i.severity == "ERROR"]
    assert len(error_issues) == 0, f"Found validation errors: {[i.to_dict() for i in error_issues]}"


def test_evidence_urls_are_valid():
    final_json_path = Path("data/processed/apps_final.json")
    with open(final_json_path, "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    for item in raw_data:
        assert len(item["evidence"]) > 0, f"App {item['app_name']} has zero evidence items"
        for ev in item["evidence"]:
            assert ev["url"].startswith("http://") or ev["url"].startswith("https://"), (
                f"Invalid URL for {item['app_name']}: {ev['url']}"
            )
