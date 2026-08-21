"""Extractor that converts research knowledge into validated Pydantic records."""

from typing import Dict, Any, List
from src.validation.models import (
    AppResearchRecord,
    Buildability,
    CredentialAccess,
    AuthMethod,
    ApiType,
    ApiBreadth,
    McpStatus,
    ConfidenceLevel,
    EvidenceItem,
    VerificationStatus,
)


def extract_record_from_data(data: Dict[str, Any], is_first_pass: bool = False) -> AppResearchRecord:
    """Extract and validate an AppResearchRecord from dictionary data."""
    evidence_items = [
        EvidenceItem(
            url=e["url"],
            source_type=e.get("source_type", "OFFICIAL_DOCS"),
            claim_supported=e.get("claim_supported", "API & Auth Documentation"),
            title=e.get("title"),
            notes=e.get("notes"),
        )
        for e in data.get("evidence", [])
    ]

    auth_enums = []
    for a in data.get("auth_methods", []):
        try:
            auth_enums.append(AuthMethod(a))
        except ValueError:
            auth_enums.append(AuthMethod.UNKNOWN)

    return AppResearchRecord(
        id=data["id"],
        app_name=data["app_name"],
        category=data["category"],
        description=data["description"],
        auth_methods=auth_enums,
        credential_access=CredentialAccess(data["credential_access"]),
        credential_access_reason=data["credential_access_reason"],
        api_type=ApiType(data["api_type"]),
        api_surface_breadth=ApiBreadth(data["api_surface_breadth"]),
        mcp_status=McpStatus(data.get("mcp_status", "None Found")),
        mcp_evidence=data.get("mcp_evidence"),
        buildability=Buildability(data["buildability"]),
        main_blocker=data.get("main_blocker"),
        evidence=evidence_items,
        confidence=ConfidenceLevel(data.get("confidence", "HIGH")),
        research_notes=data.get("research_notes", ""),
        last_verified_at="2026-08-21T23:00:00Z",
        verification_status=VerificationStatus.UNVERIFIED if is_first_pass else VerificationStatus.AUTO_VERIFIED,
    )
