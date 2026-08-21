"""Rule validator and consistency checks for app research records."""

from typing import List, Tuple
from src.validation.models import (
    AppResearchRecord,
    Buildability,
    CredentialAccess,
    McpStatus,
)


class ValidationIssue:
    def __init__(self, record_id: int, app_name: str, issue_type: str, message: str, severity: str = "ERROR"):
        self.record_id = record_id
        self.app_name = app_name
        self.issue_type = issue_type
        self.message = message
        self.severity = severity

    def to_dict(self):
        return {
            "record_id": self.record_id,
            "app_name": self.app_name,
            "issue_type": self.issue_type,
            "severity": self.severity,
            "message": self.message,
        }


def validate_record(record: AppResearchRecord) -> List[ValidationIssue]:
    """Validate a single research record against domain invariants."""
    issues: List[ValidationIssue] = []

    # 1. Evidence check: Every substantive record needs evidence
    if record.buildability != Buildability.UNKNOWN and not record.evidence:
        issues.append(ValidationIssue(
            record_id=record.id,
            app_name=record.app_name,
            issue_type="MISSING_EVIDENCE",
            message=f"Record has buildability={record.buildability} but zero evidence URLs provided.",
            severity="ERROR",
        ))

    # 2. Self-serve claim without credential evidence
    if record.credential_access in (CredentialAccess.SELF_SERVE, CredentialAccess.TRIAL):
        has_access_evidence = any(
            "credential" in e.claim_supported.lower() or "auth" in e.claim_supported.lower() or "docs" in e.claim_supported.lower()
            for e in record.evidence
        )
        if not has_access_evidence and record.evidence:
            issues.append(ValidationIssue(
                record_id=record.id,
                app_name=record.app_name,
                issue_type="UNSUBSTANTIATED_SELF_SERVE",
                message="Record claims self-serve access without credential/auth evidence citation.",
                severity="WARNING",
            ))

    # 3. MCP claim verification
    if record.mcp_status in (McpStatus.OFFICIAL_MCP, McpStatus.COMMUNITY_MCP):
        if not record.mcp_evidence:
            issues.append(ValidationIssue(
                record_id=record.id,
                app_name=record.app_name,
                issue_type="MISSING_MCP_EVIDENCE",
                message=f"Record claims {record.mcp_status} but mcp_evidence field is empty.",
                severity="ERROR",
            ))

    # 4. Consistency: If buildability is READY, credential access cannot be CONTACT_SALES or PARTNER_REQUIRED
    if record.buildability == Buildability.READY and record.credential_access in (
        CredentialAccess.CONTACT_SALES,
        CredentialAccess.PARTNER_REQUIRED,
    ):
        issues.append(ValidationIssue(
            record_id=record.id,
            app_name=record.app_name,
            issue_type="INCONSISTENT_BUILDABILITY_GATED",
            message=f"Buildability is marked READY but credential_access is {record.credential_access}.",
            severity="ERROR",
        ))

    # 5. Consistency: If buildability is GATED, main blocker should be populated
    if record.buildability == Buildability.GATED and not record.main_blocker:
        issues.append(ValidationIssue(
            record_id=record.id,
            app_name=record.app_name,
            issue_type="MISSING_BLOCKER_FOR_GATED",
            message="Record is marked GATED but main_blocker description is empty.",
            severity="WARNING",
        ))

    return issues


def validate_dataset(records: List[AppResearchRecord]) -> Tuple[bool, List[ValidationIssue]]:
    """Validate full dataset of 100 apps."""
    all_issues: List[ValidationIssue] = []

    # Completeness check: must have exactly 100 records with unique IDs 1-100
    seen_ids = set()
    for rec in records:
        if rec.id in seen_ids:
            all_issues.append(ValidationIssue(
                record_id=rec.id,
                app_name=rec.app_name,
                issue_type="DUPLICATE_ID",
                message=f"Duplicate app ID: {rec.id}",
                severity="ERROR",
            ))
        seen_ids.add(rec.id)
        all_issues.extend(validate_record(rec))

    missing_ids = set(range(1, 101)) - seen_ids
    if missing_ids:
        for mid in missing_ids:
            all_issues.append(ValidationIssue(
                record_id=mid,
                app_name=f"Missing #{mid}",
                issue_type="MISSING_APP",
                message=f"App with ID {mid} is missing from dataset.",
                severity="ERROR",
            ))

    has_errors = any(i.severity == "ERROR" for i in all_issues)
    return (not has_errors, all_issues)
