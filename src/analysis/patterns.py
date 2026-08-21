"""Pattern analysis and clustering engine across the 100 research apps."""

import json
from collections import Counter
from pathlib import Path
from typing import Dict, Any, List
import pandas as pd
from rich.console import Console

console = Console()


def compute_patterns(final_dataset_path: Path = Path("data/processed/apps_final.json")) -> Dict[str, Any]:
    """Compute comprehensive aggregate statistics and strategic clusters across all 100 apps."""
    with open(final_dataset_path, "r", encoding="utf-8") as f:
        apps = json.load(f)

    total_apps = len(apps)
    assert total_apps == 100, f"Expected 100 apps, got {total_apps}"

    # 1. Auth Method Distribution (apps can support multiple auth methods)
    auth_counter = Counter()
    for app in apps:
        for auth in app["auth_methods"]:
            auth_counter[auth] += 1

    # 2. Credential Access Breakdown
    access_counter = Counter(app["credential_access"] for app in apps)
    self_serve_total = access_counter["SELF_SERVE"] + access_counter["TRIAL"]
    gated_total = access_counter["PAID_REQUIRED"] + access_counter["PARTNER_REQUIRED"] + access_counter["CONTACT_SALES"]

    # 3. Buildability Verdict Breakdown
    buildability_counter = Counter(app["buildability"] for app in apps)

    # 4. API Surface & Protocol Breakdown
    api_type_counter = Counter(app["api_type"] for app in apps)
    api_breadth_counter = Counter(app["api_surface_breadth"] for app in apps)

    # 5. MCP Ecosystem Prevalence
    mcp_counter = Counter(app["mcp_status"] for app in apps)
    mcp_available_count = total_apps - mcp_counter["None Found"]

    # 6. Category Breakdown Analysis
    categories = sorted(list(set(app["category"] for app in apps)))
    category_insights = []

    for cat in categories:
        cat_apps = [a for a in apps if a["category"] == cat]
        cat_total = len(cat_apps)
        cat_ready = sum(1 for a in cat_apps if a["buildability"] == "READY")
        cat_caveat = sum(1 for a in cat_apps if a["buildability"] == "BUILDABLE_WITH_CAVEAT")
        cat_gated = sum(1 for a in cat_apps if a["buildability"] == "GATED")
        cat_blocked = sum(1 for a in cat_apps if a["buildability"] == "BLOCKED")
        cat_self_serve = sum(1 for a in cat_apps if a["credential_access"] in ("SELF_SERVE", "TRIAL"))
        cat_mcp = sum(1 for a in cat_apps if a["mcp_status"] != "None Found")

        # Top auth in category
        cat_auths = Counter()
        for a in cat_apps:
            for auth in a["auth_methods"]:
                cat_auths[auth] += 1
        top_auth = cat_auths.most_common(1)[0][0] if cat_auths else "Unknown"

        category_insights.append({
            "category": cat,
            "total_apps": cat_total,
            "ready_count": cat_ready,
            "caveat_count": cat_caveat,
            "gated_count": cat_gated,
            "blocked_count": cat_blocked,
            "self_serve_pct": round((cat_self_serve / cat_total) * 100, 1),
            "ready_pct": round(((cat_ready + cat_caveat) / cat_total) * 100, 1),
            "mcp_count": cat_mcp,
            "top_auth": top_auth,
        })

    # Sort categories by readiness
    category_insights_sorted = sorted(category_insights, key=lambda x: x["ready_count"], reverse=True)

    # 7. Common Blockers Analysis
    blockers = [app["main_blocker"] for app in apps if app.get("main_blocker")]
    blocker_themes = {
        "Enterprise / Paid Plan Paywall": sum(1 for a in apps if a.get("credential_access") == "PAID_REQUIRED" or (a.get("main_blocker") and "paid" in a["main_blocker"].lower())),
        "Sales / Procurement Gate": sum(1 for a in apps if a.get("credential_access") == "CONTACT_SALES"),
        "Formal Partner / App Review Gate": sum(1 for a in apps if a.get("credential_access") == "PARTNER_REQUIRED" or (a.get("main_blocker") and "partner" in a["main_blocker"].lower())),
        "Corporate KYC / Underwriting": sum(1 for a in apps if a.get("main_blocker") and ("kyc" in a["main_blocker"].lower() or "underwriting" in a["main_blocker"].lower() or "us business" in a["main_blocker"].lower())),
        "CLI / Standalone Tool (No Remote API)": sum(1 for a in apps if a.get("api_type") == "CLI Only"),
        "No Public Developer API": sum(1 for a in apps if a.get("buildability") == "BLOCKED"),
    }

    # 8. Strategic App Clustering (Actionable 4-Quadrant Framework)
    # Quadrant 1: Tier 1 Instant Wins (Ready, Self-Serve, Broad API / Existing MCP)
    instant_wins = [
        {"id": a["id"], "name": a["app_name"], "category": a["category"], "mcp": a["mcp_status"]}
        for a in apps
        if a["buildability"] == "READY" and a["credential_access"] in ("SELF_SERVE", "TRIAL") and a["mcp_status"] in ("Official MCP", "Community MCP", "Composio Native")
    ]

    # Quadrant 2: High-Value Strategic Partnerships (Gated, High Demand Enterprise)
    strategic_outreach = [
        {"id": a["id"], "name": a["app_name"], "category": a["category"], "blocker": a["main_blocker"]}
        for a in apps
        if a["buildability"] == "GATED"
    ]

    # Quadrant 3: Buildable with Architectural Caveats (CLI execution / Meta App Reviews / Plan Gates)
    caveat_apps = [
        {"id": a["id"], "name": a["app_name"], "category": a["category"], "blocker": a["main_blocker"]}
        for a in apps
        if a["buildability"] == "BUILDABLE_WITH_CAVEAT"
    ]

    # Quadrant 4: Blocked / Non-viable for Toolkits
    blocked_apps = [
        {"id": a["id"], "name": a["app_name"], "category": a["category"], "blocker": a["main_blocker"]}
        for a in apps
        if a["buildability"] == "BLOCKED"
    ]

    results = {
        "total_apps": total_apps,
        "headline_metrics": {
            "ready_pct": round((buildability_counter["READY"] / total_apps) * 100, 1),
            "buildable_with_caveat_pct": round((buildability_counter["BUILDABLE_WITH_CAVEAT"] / total_apps) * 100, 1),
            "gated_pct": round((buildability_counter["GATED"] / total_apps) * 100, 1),
            "blocked_pct": round((buildability_counter["BLOCKED"] / total_apps) * 100, 1),
            "self_serve_access_pct": round((self_serve_total / total_apps) * 100, 1),
            "gated_access_pct": round((gated_total / total_apps) * 100, 1),
            "mcp_presence_pct": round((mcp_available_count / total_apps) * 100, 1),
        },
        "auth_methods_distribution": dict(auth_counter.most_common()),
        "credential_access_distribution": dict(access_counter.most_common()),
        "buildability_distribution": dict(buildability_counter.most_common()),
        "api_types_distribution": dict(api_type_counter.most_common()),
        "api_breadth_distribution": dict(api_breadth_counter.most_common()),
        "mcp_distribution": dict(mcp_counter.most_common()),
        "category_rankings": category_insights_sorted,
        "blocker_breakdown": blocker_themes,
        "clusters": {
            "instant_wins_count": len(instant_wins),
            "instant_wins": instant_wins,
            "strategic_outreach_count": len(strategic_outreach),
            "strategic_outreach": strategic_outreach,
            "caveat_apps_count": len(caveat_apps),
            "caveat_apps": caveat_apps,
            "blocked_apps_count": len(blocked_apps),
            "blocked_apps": blocked_apps,
        },
    }

    output_path = Path("data/processed/pattern_insights.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    console.print("[bold green]✓ Pattern Analysis Engine Completed:[/bold green]")
    console.print(f"  • Ready for Toolkits Today: {results['headline_metrics']['ready_pct']}% ({buildability_counter['READY']} apps)")
    console.print(f"  • Buildable with Caveat: {results['headline_metrics']['buildable_with_caveat_pct']}% ({buildability_counter['BUILDABLE_WITH_CAVEAT']} apps)")
    console.print(f"  • Gated by Commercial/Partner Policy: {results['headline_metrics']['gated_pct']}% ({buildability_counter['GATED']} apps)")
    console.print(f"  • Blocked / No API: {results['headline_metrics']['blocked_pct']}% ({buildability_counter['BLOCKED']} apps)")
    console.print(f"  • Dominant Auth: {auth_counter.most_common(1)[0][0]} ({auth_counter.most_common(1)[0][1]} appearances)")
    console.print(f"  • MCP Existing Coverage: {results['headline_metrics']['mcp_presence_pct']}% of catalog")

    return results


if __name__ == "__main__":
    compute_patterns()
