"""Unit tests for models and validation rules."""

import pytest
from pydantic import ValidationError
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
)
from src.validation.rules import validate_record, validate_dataset


def test_valid_app_research_record():
    record = AppResearchRecord(
        id=1,
        app_name="Salesforce",
        category="CRM and Sales",
        description="Enterprise CRM and sales cloud platform",
        auth_methods=[AuthMethod.OAUTH2],
        credential_access=CredentialAccess.TRIAL,
        credential_access_reason="Free Developer Edition org allows self-serve API client registration",
        api_type=ApiType.REST_AND_GRAPHQL,
        api_surface_breadth=ApiBreadth.BROAD,
        mcp_status=McpStatus.COMMUNITY_MCP,
        mcp_evidence="https://github.com/modelcontextprotocol/servers",
        buildability=Buildability.READY,
        evidence=[
            EvidenceItem(
                url="https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/",
                claim_supported="REST API docs and OAuth2 guide",
            )
        ],
        confidence=ConfidenceLevel.HIGH,
    )
    assert record.id == 1
    assert record.app_name == "Salesforce"
    issues = validate_record(record)
    assert len(issues) == 0


def test_invalid_url_raises_validation_error():
    with pytest.raises(ValidationError):
        EvidenceItem(
            url="not_a_valid_url",
            claim_supported="test",
        )


def test_inconsistent_buildability_gated():
    record = AppResearchRecord(
        id=10,
        app_name="DealCloud",
        category="CRM and Sales",
        description="Investment banking CRM",
        auth_methods=[AuthMethod.API_KEY],
        credential_access=CredentialAccess.CONTACT_SALES,
        credential_access_reason="Requires private institutional enterprise contract",
        api_type=ApiType.REST,
        api_surface_breadth=ApiBreadth.MODERATE,
        buildability=Buildability.READY,  # Contradiction: READY but CONTACT_SALES
        evidence=[
            EvidenceItem(
                url="https://api.docs.dealcloud.com",
                claim_supported="API surface docs",
            )
        ],
    )
    issues = validate_record(record)
    assert any(i.issue_type == "INCONSISTENT_BUILDABILITY_GATED" for i in issues)
