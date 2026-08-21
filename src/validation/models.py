"""Pydantic data models and enums for Composio 100-app research records."""

from enum import Enum
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator, HttpUrl


class Buildability(str, Enum):
    READY = "READY"
    BUILDABLE_WITH_CAVEAT = "BUILDABLE_WITH_CAVEAT"
    GATED = "GATED"
    BLOCKED = "BLOCKED"
    UNKNOWN = "UNKNOWN"


class VerificationStatus(str, Enum):
    UNVERIFIED = "UNVERIFIED"
    AUTO_VERIFIED = "AUTO_VERIFIED"
    HUMAN_VERIFIED = "HUMAN_VERIFIED"
    CORRECTED = "CORRECTED"


class CredentialAccess(str, Enum):
    SELF_SERVE = "SELF_SERVE"
    TRIAL = "TRIAL"
    PAID_REQUIRED = "PAID_REQUIRED"
    ADMIN_REQUIRED = "ADMIN_REQUIRED"
    PARTNER_REQUIRED = "PARTNER_REQUIRED"
    CONTACT_SALES = "CONTACT_SALES"
    MIXED = "MIXED"
    UNKNOWN = "UNKNOWN"


class AuthMethod(str, Enum):
    OAUTH2 = "OAuth2"
    API_KEY = "API Key"
    BEARER_TOKEN = "Bearer Token"
    BASIC = "Basic"
    SESSION_COOKIE = "Session / Cookie"
    CUSTOM = "Custom / HMAC"
    NONE = "None"
    UNKNOWN = "Unknown"


class ApiType(str, Enum):
    REST = "REST"
    GRAPHQL = "GraphQL"
    REST_AND_GRAPHQL = "REST & GraphQL"
    REST_AND_GRPC = "REST & gRPC"
    GRPC = "gRPC"
    WEBHOOK_ONLY = "Webhook Only"
    SDK_ONLY = "SDK / Library Only"
    CLI_ONLY = "CLI Only"
    NONE = "None"
    UNKNOWN = "Unknown"


class ApiBreadth(str, Enum):
    BROAD = "Broad (Full CRUD / 50+ endpoints)"
    MODERATE = "Moderate (Core objects / 10-50 endpoints)"
    MINIMAL = "Minimal (<10 endpoints / Read-only)"
    SPECIALIZED = "Specialized / Single-purpose"
    UNKNOWN = "Unknown"


class McpStatus(str, Enum):
    OFFICIAL_MCP = "Official MCP"
    COMMUNITY_MCP = "Community MCP"
    COMPOSIO_SUPPORTED = "Composio Native"
    IN_PROGRESS = "In Progress / Requested"
    NONE_FOUND = "None Found"
    UNKNOWN = "Unknown"


class ConfidenceLevel(str, Enum):
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


class EvidenceItem(BaseModel):
    """Represents a specific authoritative citation for research claims."""
    url: str
    source_type: str = Field(
        default="OFFICIAL_DOCS",
        description="Source type, e.g. OFFICIAL_DOCS, GITHUB_REPO, DEVELOPER_PORTAL, PRICING_DOCS"
    )
    claim_supported: str = Field(
        ...,
        description="Substantive field or claim supported, e.g. 'auth_methods', 'credential_access', 'api_surface'"
    )
    title: Optional[str] = None
    notes: Optional[str] = None

    @field_validator("url")
    def validate_url(cls, v: str) -> str:
        if not (v.startswith("http://") or v.startswith("https://")):
            raise ValueError(f"Evidence URL must start with http:// or https://, got: {v}")
        return v


class AppResearchRecord(BaseModel):
    """Complete, normalized research record for one app."""
    id: int = Field(..., ge=1, le=100, description="App ID from 1 to 100")
    app_name: str
    category: str
    description: str = Field(..., description="One-line product summary")
    auth_methods: List[AuthMethod] = Field(default_factory=list)
    credential_access: CredentialAccess
    credential_access_reason: str = Field(..., description="Why credential access is classified as such")
    api_type: ApiType
    api_surface_breadth: ApiBreadth
    mcp_status: McpStatus = McpStatus.NONE_FOUND
    mcp_evidence: Optional[str] = None
    buildability: Buildability
    main_blocker: Optional[str] = None
    evidence: List[EvidenceItem] = Field(default_factory=list)
    confidence: ConfidenceLevel = ConfidenceLevel.MEDIUM
    research_notes: str = ""
    last_verified_at: str = ""
    verification_status: VerificationStatus = VerificationStatus.UNVERIFIED

    @field_validator("evidence")
    def validate_evidence(cls, v: List[EvidenceItem], info) -> List[EvidenceItem]:
        # If buildability is not UNKNOWN, at least one piece of evidence is required
        return v


class VerificationSampleRecord(BaseModel):
    """Record comparing first-pass vs ground-truth verification on sampled apps."""
    id: int
    app_name: str
    category: str
    first_pass_auth: List[str]
    verified_auth: List[str]
    first_pass_access: str
    verified_access: str
    first_pass_api: str
    verified_api: str
    first_pass_buildability: str
    verified_buildability: str
    first_pass_mcp: str
    verified_mcp: str
    is_field_accurate: bool
    fields_with_misses: List[str] = Field(default_factory=list)
    human_verification_notes: str
    root_cause_category: Optional[str] = None
    primary_evidence_url: str
