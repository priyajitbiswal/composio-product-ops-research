"""Tests for pattern analysis metrics, clustering math, and HTML generation."""

import json
from pathlib import Path


def test_pattern_metrics_reconciliation():
    pattern_path = Path("data/processed/pattern_insights.json")
    assert pattern_path.exists(), "Pattern insights file missing"

    with open(pattern_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    assert data["total_apps"] == 100

    # Buildability sum
    b_dist = data["buildability_distribution"]
    assert sum(b_dist.values()) == 100

    # Credential access sum
    a_dist = data["credential_access_distribution"]
    assert sum(a_dist.values()) == 100

    # Headline percentages sum to ~100
    metrics = data["headline_metrics"]
    total_pct = metrics["ready_pct"] + metrics["buildable_with_caveat_pct"] + metrics["gated_pct"] + metrics["blocked_pct"]
    assert abs(total_pct - 100.0) < 0.1


def test_html_case_study_output():
    html_path = Path("dist/index.html")
    assert html_path.exists(), "dist/index.html missing"

    content = html_path.read_text(encoding="utf-8")
    assert len(content) > 10000, "HTML content unexpectedly short"
    assert "Composio" in content
    assert "The Four Macro Clusters" in content
    assert "Representative 25-App Stratified Audit Sample" in content
    assert "filterMatrix" in content

    # Check key apps are present in HTML table
    assert "Salesforce" in content
    assert "HubSpot" in content
    assert "Stripe" in content
    assert "GitHub" in content
    assert "Sherlock" in content
    assert "Devin" in content
