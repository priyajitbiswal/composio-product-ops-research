"""Authoritative knowledge base for the 100 research apps."""

from typing import Dict, Any, List

RESEARCH_KNOWLEDGE_BASE: List[Dict[str, Any]] = [
    # 1. CRM and Sales
    {
        "id": 1,
        "app_name": "Salesforce",
        "category": "CRM and Sales",
        "description": "Enterprise customer relationship management and sales automation platform",
        "auth_methods": ["OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free Developer Edition org allows instant self-serve Connected App creation and API client registration.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.salesforce.com/docs/atlas.en-us.api_rest.meta/api_rest/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API Reference and endpoint breadth",
                "title": "Salesforce REST API Developer Guide"
            },
            {
                "url": "https://developer.salesforce.com/signup",
                "source_type": "DEVELOPER_PORTAL",
                "claim_supported": "Free Developer Edition signup without credit card",
                "title": "Salesforce Developer Edition Signup"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Very mature API ecosystem. Connected Apps provide standard OAuth2 authorization code and client credentials flows."
    },
    {
        "id": 2,
        "app_name": "HubSpot",
        "category": "CRM and Sales",
        "description": "Inbound marketing, sales CRM, and customer service platform",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer accounts provide private apps and public OAuth app registration with test portals.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.hubspot.com/docs/api/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API overview and Private App access tokens",
                "title": "HubSpot API Overview"
            },
            {
                "url": "https://developers.hubspot.com/docs/api/working-with-oauth",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "OAuth2 protocol details",
                "title": "HubSpot OAuth Quickstart"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Private App tokens offer instant single-account setup; OAuth2 enables multi-tenant distribution."
    },
    {
        "id": 3,
        "app_name": "Pipedrive",
        "category": "CRM and Sales",
        "description": "Pipeline-centric sales CRM and deal tracking software",
        "auth_methods": ["OAuth2", "API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Developer sandbox accounts and 14-day free trials allow instant API token generation.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/pipedrive/developer-hub",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.pipedrive.com/docs/api/v1",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v1 endpoints and Personal API token / OAuth2",
                "title": "Pipedrive API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Simple REST API covering deals, persons, organizations, and activities."
    },
    {
        "id": 4,
        "app_name": "Attio",
        "category": "CRM and Sales",
        "description": "Next-generation real-time CRM with customizable data model",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes instant API key generation in workspace settings.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Composio Native",
        "mcp_evidence": "https://docs.composio.dev/tools/attio",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.attio.com/docs/getting-started",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "API keys and REST endpoints for objects, records, and lists",
                "title": "Attio Developers Getting Started"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Modern developer experience with clean JSON schemas and fast rate limits."
    },
    {
        "id": 5,
        "app_name": "Twenty",
        "category": "CRM and Sales",
        "description": "Open-source CRM alternative to Salesforce with modern stack",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Open-source software; self-hosted or cloud free tier with instant API keys.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/twentyhq/twenty",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://twenty.com/developers",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "GraphQL and REST endpoints with open source schema",
                "title": "Twenty Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Both REST and GraphQL interfaces are auto-generated from custom object definitions."
    },
    {
        "id": 6,
        "app_name": "Podio",
        "category": "CRM and Sales",
        "description": "Customizable work management and collaborative sales platform (Citrix)",
        "auth_methods": ["OAuth2", "API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free account allows creating apps and API keys in developer settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Legacy XML/JSON API with strict rate limiting and infrequent maintenance.",
        "evidence": [
            {
                "url": "https://podio.com/developers/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, App authentication, and rate limits",
                "title": "Podio API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Solid API coverage but older design patterns."
    },
    {
        "id": 7,
        "app_name": "Zoho CRM",
        "category": "CRM and Sales",
        "description": "Comprehensive customer relationship management suite",
        "auth_methods": ["OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Zoho Developer Console is free and allows instant client registration across datacenters.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://www.zoho.com/crm/developer/docs/api/v6/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v6 reference and multi-DC OAuth2",
                "title": "Zoho CRM API v6 Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires datacenter domain awareness (.com, .eu, .in) during OAuth handshake."
    },
    {
        "id": 8,
        "app_name": "Close",
        "category": "CRM and Sales",
        "description": "Inside sales CRM with integrated calling, SMS, and email automation",
        "auth_methods": ["API Key", "Basic"],
        "credential_access": "TRIAL",
        "credential_access_reason": "14-day free trial provides full API keys without credit card.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.close.com/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API endpoints, API key basic auth, and webhooks",
                "title": "Close API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Developer-friendly REST API using API key as username in HTTP Basic auth."
    },
    {
        "id": 9,
        "app_name": "Copper",
        "category": "CRM and Sales",
        "description": "Google Workspace-native CRM for agency and relationship workflows",
        "auth_methods": ["API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "14-day trial provides API keys (User Email + API Key headers).",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Requires custom dual-header auth (X-PW-AccessToken and X-PW-UserEmail) rather than standard Bearer.",
        "evidence": [
            {
                "url": "https://developer.copper.com/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs and custom header authentication",
                "title": "Copper Developer Portal"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Custom auth headers required for all API requests."
    },
    {
        "id": 10,
        "app_name": "DealCloud",
        "category": "CRM and Sales",
        "description": "CRM and deal management platform purpose-built for financial services and private equity",
        "auth_methods": ["Bearer Token", "API Key"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Private enterprise platform requiring institutional enterprise contract and sales enablement.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "No self-serve developer access; credentials require institutional contract and manual provisioning.",
        "evidence": [
            {
                "url": "https://api.docs.dealcloud.com",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and institutional client auth",
                "title": "DealCloud API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Documentation exists but developer credentials cannot be obtained self-serve."
    },

    # 2. Support and Helpdesk
    {
        "id": 11,
        "app_name": "Zendesk",
        "category": "Support and Helpdesk",
        "description": "Enterprise customer service and ticketing software suite",
        "auth_methods": ["OAuth2", "API Key", "Basic"],
        "credential_access": "TRIAL",
        "credential_access_reason": "14-day free trial or Zendesk Developer Account allows instant API token generation.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.zendesk.com/api-reference/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST Core API endpoints, OAuth2, and API tokens",
                "title": "Zendesk Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Very broad surface covering tickets, users, macros, satisfaction ratings, and webhooks."
    },
    {
        "id": 12,
        "app_name": "Intercom",
        "category": "Support and Helpdesk",
        "description": "AI-first customer service platform with conversational messaging and helpdesk",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer workspace provides immediate Access Tokens for workspace-level development.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.intercom.com/docs/build-an-app/learn-more/authentication-methods",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Access token and OAuth2 authentication docs",
                "title": "Intercom Developer Auth"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well documented REST API with rich support for conversations, contacts, articles, and Fin AI."
    },
    {
        "id": 13,
        "app_name": "Freshdesk",
        "category": "Support and Helpdesk",
        "description": "Cloud-based customer support software and ticketing platform",
        "auth_methods": ["API Key", "Basic"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes API key accessible directly in user profile settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/freshdesk/freshdesk-samples",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.freshdesk.com/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 and API Key authentication",
                "title": "Freshdesk API v2 Docs"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard HTTP Basic auth using API key as username against subdomain.freshdesk.com."
    },
    {
        "id": 14,
        "app_name": "Front",
        "category": "Support and Helpdesk",
        "description": "Customer communications hub uniting inbox, ticketing, and collaboration",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "7-day free trial allows creating API tokens and developer apps in company settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://dev.frontapp.com/docs/getting-started",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST Core API and API token authentication",
                "title": "Front Developer Docs"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Covers inboxes, conversations, messages, channels, tags, and analytics."
    },
    {
        "id": 15,
        "app_name": "Pylon",
        "category": "Support and Helpdesk",
        "description": "B2B support platform built for Slack-first customer operations",
        "auth_methods": ["Bearer Token", "API Key"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Targeted at B2B enterprise teams; requires sales consultation or paid workspace onboarding.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "No instant self-serve developer tier; access requires paid customer onboarding.",
        "evidence": [
            {
                "url": "https://docs.usepylon.com/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "API documentation and workspace API key requirements",
                "title": "Pylon Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Fast growing B2B support tool; API requires active paid team workspace."
    },
    {
        "id": 16,
        "app_name": "LiveAgent",
        "category": "Support and Helpdesk",
        "description": "Omnichannel helpdesk and live chat support software",
        "auth_methods": ["API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "14-day free trial provides access to API keys under Configuration -> System -> API.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://support.liveagent.com/061754-LiveAgent-REST-API-v3",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v3 docs and API key header authentication",
                "title": "LiveAgent REST API v3"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "REST API v3 has Swagger/OpenAPI specifications."
    },
    {
        "id": 17,
        "app_name": "Plain",
        "category": "Support and Helpdesk",
        "description": "API-first customer service platform built for software teams",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free starter tier allows creating API keys instantly in the web app settings.",
        "api_type": "GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/team-plain/plain-mcp-server",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://plain.com/docs/graphql/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "GraphQL API docs and workspace token auth",
                "title": "Plain GraphQL Documentation"
            },
            {
                "url": "https://github.com/team-plain/plain-mcp-server",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official MCP server repository",
                "title": "Plain MCP Server on GitHub"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "First-class GraphQL API with official MCP server for AI agent workflows."
    },
    {
        "id": 18,
        "app_name": "Help Scout",
        "category": "Support and Helpdesk",
        "description": "Help desk and shared inbox software for customer service teams",
        "auth_methods": ["OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "15-day free trial allows registering OAuth2 apps with client ID and secret.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.helpscout.com/mailbox-api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Mailbox API 2.0 with OAuth2 client credentials / auth code",
                "title": "Help Scout Mailbox API 2.0"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well structured REST API 2.0 requiring OAuth2 client credentials or authorization code token exchange."
    },
    {
        "id": 19,
        "app_name": "Gorgias",
        "category": "Support and Helpdesk",
        "description": "Ecommerce-focused helpdesk and customer service tool for Shopify/BigCommerce",
        "auth_methods": ["Basic", "OAuth2", "API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "7-day trial provides API Key and REST access in account settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.gorgias.com/reference/introduction",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference and HTTP Basic / API Key authentication",
                "title": "Gorgias Developer Docs"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Comprehensive REST API for tickets, customer data, and ecommerce store integration."
    },
    {
        "id": 20,
        "app_name": "Gladly",
        "category": "Support and Helpdesk",
        "description": "People-centered customer service platform for retail and enterprise brands",
        "auth_methods": ["Basic", "Bearer Token"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Enterprise-only CX platform requiring enterprise onboarding and contract.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "No self-serve developer tier; API keys are issued exclusively to contracted enterprise tenants.",
        "evidence": [
            {
                "url": "https://developer.gladly.com/rest/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and enterprise security model",
                "title": "Gladly REST API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Clean REST API documentation is public, but credentials require paid enterprise contract."
    },

    # 3. Communications and Messaging
    {
        "id": 21,
        "app_name": "Slack",
        "category": "Communications and Messaging",
        "description": "Workplace collaboration, chat channels, and messaging platform",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free workspace enables instant Slack App creation and Bot User OAuth token generation at api.slack.com.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers/tree/main/src/slack",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://api.slack.com/methods",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Web API methods list and bot token scopes",
                "title": "Slack Web API Methods"
            },
            {
                "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/slack",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Model Context Protocol Slack Server implementation",
                "title": "Official MCP Slack Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Gold-standard API documentation with Granular Scopes and official MCP server."
    },
    {
        "id": 22,
        "app_name": "Twilio",
        "category": "Communications and Messaging",
        "description": "Cloud communications platform for SMS, voice, video, and email APIs",
        "auth_methods": ["Basic", "API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free trial with trial credit and test credentials provided upon phone-verified signup.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://www.twilio.com/docs/usage/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, Account SID + Auth Token Basic Auth",
                "title": "Twilio REST API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard HTTP Basic auth using Account SID and Auth Token."
    },
    {
        "id": 23,
        "app_name": "Zoho Cliq",
        "category": "Communications and Messaging",
        "description": "Business team messaging and collaboration platform",
        "auth_methods": ["OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free tier enables creating bots and client apps in Zoho Developer Console.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://www.zoho.com/cliq/help/restapi/v2/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 and OAuth2 scopes for chat, bots, and channels",
                "title": "Zoho Cliq REST API v2"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well documented REST API for messaging, channels, and automated bot responses."
    },
    {
        "id": 24,
        "app_name": "Lark (Larksuite)",
        "category": "Communications and Messaging",
        "description": "Enterprise collaboration suite combining chat, calendar, docs, and video meetings",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer console allows creating custom apps and obtaining tenant access tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/larksuite/open-platform-samples",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://open.larksuite.com/document/home/index",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Open Platform docs and tenant_access_token auth flow",
                "title": "Lark Open Platform Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Rich REST API supporting bots, spreadsheet manipulation, approvals, and chats."
    },
    {
        "id": 25,
        "app_name": "Pumble",
        "category": "Communications and Messaging",
        "description": "Team chat and business communication app from CAKE.com",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan supports creating workspace bot tokens and webhooks via developer portal.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://pumble.com/help/integrations/custom-integrations/bot-tokens/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Bot token generation and REST messaging API",
                "title": "Pumble Bot Integration Guide"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Focused REST API modeled closely after Slack's bot architecture."
    },
    {
        "id": 26,
        "app_name": "Discord",
        "category": "Communications and Messaging",
        "description": "Voice, video, and text communication service for communities and gaming",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer portal allows creating bot tokens and OAuth2 client IDs instantly.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://discord.com/developers/docs/reference",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v10 and Gateway WebSocket documentation",
                "title": "Discord Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Extensive REST and Gateway API surface; Bot token authentication requires 'Bot <TOKEN>' header."
    },
    {
        "id": 27,
        "app_name": "Telegram",
        "category": "Communications and Messaging",
        "description": "Cloud-based mobile and desktop messaging app with extensive bot ecosystem",
        "auth_methods": ["API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "BotFather gives instant Bot API HTTP tokens for free without credit card.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://core.telegram.org/bots/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "HTTP Bot API endpoints and BotFather token provisioning",
                "title": "Telegram Bot API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Token embedded directly into URL path (https://api.telegram.org/bot<token>/METHOD_NAME)."
    },
    {
        "id": 28,
        "app_name": "WhatsApp Business",
        "category": "Communications and Messaging",
        "description": "Meta messaging API for businesses to converse with customers on WhatsApp",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Meta Developer Portal provides Cloud API sandbox test phone numbers and temporary tokens for free.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Production tier requires Meta Business Verification and template message pre-approval.",
        "evidence": [
            {
                "url": "https://developers.facebook.com/docs/whatsapp/cloud-api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Cloud API get started guide, System User access tokens",
                "title": "WhatsApp Business Cloud API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Sandbox is self-serve; full production use requires Meta Business Manager verification."
    },
    {
        "id": 29,
        "app_name": "Aircall",
        "category": "Communications and Messaging",
        "description": "Cloud-based voice call center and phone system for sales and support",
        "auth_methods": ["Basic", "OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "7-day trial provides API ID and API Token in company dashboard under Integrations.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.aircall.io/api-references/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, calls, contacts, users, and Basic Auth",
                "title": "Aircall Developer API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "HTTP Basic auth with API ID as username and API Token as password."
    },
    {
        "id": 30,
        "app_name": "Vonage",
        "category": "Communications and Messaging",
        "description": "Cloud communications API platform for SMS, voice, video, and verification",
        "auth_methods": ["API Key", "Bearer Token", "Basic"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free trial credit (€2) upon signup with API Key, Secret, and JWT private keys.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.vonage.com/en/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, JWT application auth, and SMS/Voice APIs",
                "title": "Vonage API Developer Center"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Uses API key/secret for legacy SMS and RSA-signed JWTs for Vonage Voice/Messages APIs."
    },

    # 4. Marketing, Ads, Email and Social
    {
        "id": 31,
        "app_name": "Google Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "Google online advertising platform for search, display, and video campaigns",
        "auth_methods": ["OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Test accounts and test developer tokens can be created self-serve; production developer token requires review.",
        "api_type": "REST & gRPC",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Production developer token requires formal application review by Google Ads API compliance team.",
        "evidence": [
            {
                "url": "https://developers.google.com/google-ads/api/docs/first-call/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "OAuth2 flow and developer token prerequisites",
                "title": "Google Ads API Quickstart"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires OAuth2 + developer-token header in every gRPC/REST request."
    },
    {
        "id": 32,
        "app_name": "Meta Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "Meta marketing platform for Facebook and Instagram ad management",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Development mode access is self-serve on Meta for Developers; Standard access requires App Review.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Requires Meta App Review and Business Verification for accessing ad accounts outside the developer's sandbox.",
        "evidence": [
            {
                "url": "https://developers.facebook.com/docs/marketing-apis",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Marketing API documentation, access tokens, and ad management endpoints",
                "title": "Meta Marketing API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Graph API REST endpoints under graph.facebook.com/v20.0/."
    },
    {
        "id": 33,
        "app_name": "LinkedIn Ads",
        "category": "Marketing, Ads, Email and Social",
        "description": "B2B advertising platform for sponsored content and lead generation",
        "auth_methods": ["OAuth2"],
        "credential_access": "PARTNER_REQUIRED",
        "credential_access_reason": "Creating a developer app is self-serve, but the Marketing Developer Platform product requires a gated application.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "Marketing Developer Platform access requires LinkedIn partner approval and business justification.",
        "evidence": [
            {
                "url": "https://learn.microsoft.com/en-us/linkedin/marketing/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Marketing Developer Platform overview and application requirements",
                "title": "LinkedIn Marketing Developer Platform"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Rigid partnership gating for advertising APIs compared to open social sharing."
    },
    {
        "id": 34,
        "app_name": "GoHighLevel",
        "category": "Marketing, Ads, Email and Social",
        "description": "All-in-one sales and marketing automation platform for marketing agencies",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "Requires active Agency plan subscription ($97+/mo) to access API keys and Marketplace apps.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/highlevel/api-docs",
        "buildability": "GATED",
        "main_blocker": "No free developer tier; requires paid agency subscription to provision developer keys.",
        "evidence": [
            {
                "url": "https://highlevel.stoplight.io/docs/integrations",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "API v2 documentation and Marketplace OAuth2",
                "title": "HighLevel API v2 Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "API v2 supports location-level keys and OAuth2 marketplace integrations."
    },
    {
        "id": 35,
        "app_name": "Mailchimp",
        "category": "Marketing, Ads, Email and Social",
        "description": "Email marketing automation and newsletter delivery platform",
        "auth_methods": ["API Key", "OAuth2", "Basic"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account enables creating API keys instantly in account extras.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://mailchimp.com/developer/marketing/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Marketing API v3.0, datacenter routing, and API key auth",
                "title": "Mailchimp Marketing API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires datacenter prefix (e.g. us19) parsed from the API key string."
    },
    {
        "id": 36,
        "app_name": "Klaviyo",
        "category": "Marketing, Ads, Email and Social",
        "description": "Ecommerce marketing automation platform for email and SMS",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account allows creating private API keys and OAuth apps in Settings -> API Keys.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.klaviyo.com/en/reference/api_overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "New JSON:API standard REST API and API key auth",
                "title": "Klaviyo API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Complies with JSON:API specifications using 'Klaviyo-API-Key <KEY>' authorization header."
    },
    {
        "id": 37,
        "app_name": "systeme.io",
        "category": "Marketing, Ads, Email and Social",
        "description": "All-in-one marketing platform and sales funnel builder",
        "auth_methods": ["API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes Public API key generation under Account Settings -> Public API Keys.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://systeme.io/api-documentation",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Public REST API docs, contacts, tags, and funnels",
                "title": "systeme.io API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Simple REST API using X-API-Key header."
    },
    {
        "id": 38,
        "app_name": "Pinterest",
        "category": "Marketing, Ads, Email and Social",
        "description": "Visual discovery, bookmarking, and advertising platform",
        "auth_methods": ["OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer account allows creating apps and generating trial tokens for sandbox testing.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.pinterest.com/docs/api/v5/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v5, OAuth2 authorization, and pin management",
                "title": "Pinterest API v5 Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "REST API v5 provides full support for boards, pins, analytics, and conversion tags."
    },
    {
        "id": 39,
        "app_name": "Threads (Meta)",
        "category": "Marketing, Ads, Email and Social",
        "description": "Meta text-based social conversation platform",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Threads API is available in Meta for Developers with self-serve test accounts.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.facebook.com/docs/threads",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Threads API overview, publishing, insights, and OAuth2",
                "title": "Threads API Developer Guide"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Modern REST API launched in 2024 for publishing posts, replies, and reading analytics."
    },
    {
        "id": 40,
        "app_name": "SendGrid",
        "category": "Marketing, Ads, Email and Social",
        "description": "Cloud transactional and marketing email delivery platform (Twilio)",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan (100 emails/day) includes immediate API Key generation with custom permission scopes.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.sendgrid.com/api-reference/how-to-use-the-sendgrid-v3-api/authentication",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "v3 API documentation and API Key Bearer authentication",
                "title": "SendGrid v3 API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard Bearer authorization header with fine-grained API key permissions."
    },

    # 5. Ecommerce
    {
        "id": 41,
        "app_name": "Shopify",
        "category": "Ecommerce",
        "description": "Global commerce platform powering online stores and retail POS",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Shopify Partners accounts are free and provide unlimited development stores and test credentials.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/Shopify/shopify-mcp-server",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://shopify.dev/docs/api/admin-graphql",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Admin GraphQL API and Developer Partner store access",
                "title": "Shopify Admin API Documentation"
            },
            {
                "url": "https://github.com/Shopify/shopify-mcp-server",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Shopify MCP server repository",
                "title": "Shopify MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Industry benchmark for developer platform with rich GraphQL API and official MCP tooling."
    },
    {
        "id": 42,
        "app_name": "WooCommerce",
        "category": "Ecommerce",
        "description": "Open-source ecommerce plugin built for WordPress",
        "auth_methods": ["Basic", "OAuth2", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Open source self-hosted software; Consumer Key & Secret generated in WP Admin settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://woocommerce.com/document/woocommerce-rest-api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v3 docs and Consumer Key/Secret authentication",
                "title": "WooCommerce REST API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Uses HTTP Basic auth over HTTPS (Consumer Key as user, Consumer Secret as password)."
    },
    {
        "id": 43,
        "app_name": "BigCommerce",
        "category": "Ecommerce",
        "description": "Open SaaS ecommerce platform for mid-market and enterprise brands",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "15-day free trial or free developer sandbox allows generating API accounts and tokens.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.bigcommerce.com/docs/rest-management",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST Management API and X-Auth-Token authentication",
                "title": "BigCommerce Developer Portal"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Uses X-Auth-Token header and store-hash path routing."
    },
    {
        "id": 44,
        "app_name": "Salesforce Commerce Cloud",
        "category": "Ecommerce",
        "description": "Enterprise B2C and B2B digital commerce platform (Demandware)",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Requires active Salesforce Commerce Cloud contract and Account Manager client credentials.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "No self-serve sandbox; credentials require contracted tenant access and Account Manager setup.",
        "evidence": [
            {
                "url": "https://developer.salesforce.com/docs/commerce/commerce-api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Salesforce Commerce API (SCAPI) and SLAS OAuth2",
                "title": "Salesforce Commerce API (SCAPI)"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well documented SCAPI/SLAS, but inaccessible without enterprise client contract."
    },
    {
        "id": 45,
        "app_name": "Magento (Adobe Commerce)",
        "category": "Ecommerce",
        "description": "Flexible open-source and enterprise digital commerce platform",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Open Source edition (Magento Open Source) can be run locally for free with full REST/GraphQL API tokens.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.adobe.com/commerce/webapi/get-started/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST/GraphQL Web APIs, Token-based authentication",
                "title": "Adobe Commerce Web APIs"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Both Bearer token admin integration and OAuth1.0a/2.0 authentication supported."
    },
    {
        "id": 46,
        "app_name": "Squarespace",
        "category": "Ecommerce",
        "description": "Website building, hosting, and ecommerce platform",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "Generating API Keys requires an active website on Commerce Advanced or Core plan.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Commerce API requires paid Commerce plan; limited endpoint surface outside orders/inventory.",
        "evidence": [
            {
                "url": "https://developers.squarespace.com/commerce-apis/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Commerce API overview, Bearer API keys, and plan prerequisites",
                "title": "Squarespace Commerce API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard Bearer authorization header with API keys generated in developer settings."
    },
    {
        "id": 47,
        "app_name": "Ecwid",
        "category": "Ecommerce",
        "description": "Embeddable shopping cart widget and ecommerce platform by Lightspeed",
        "auth_methods": ["OAuth2", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer account allows creating custom apps and testing in sandbox stores.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://api-docs.ecwid.com/reference/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference and OAuth2 token authentication",
                "title": "Ecwid REST API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Comprehensive REST API covering products, categories, orders, customers, and carts."
    },
    {
        "id": 48,
        "app_name": "Gumroad",
        "category": "Ecommerce",
        "description": "Creator-first ecommerce platform for digital downloads and memberships",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free creator account allows creating OAuth applications and generating Access Tokens immediately.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://gumroad.com/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and access token usage",
                "title": "Gumroad API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Simple REST API covering products, sales, subscribers, and license keys."
    },
    {
        "id": 49,
        "app_name": "Amazon Selling Partner",
        "category": "Ecommerce",
        "description": "Amazon REST API suite for marketplace sellers and vendor management",
        "auth_methods": ["OAuth2", "Custom / HMAC"],
        "credential_access": "PARTNER_REQUIRED",
        "credential_access_reason": "Requires active Professional Seller Account ($39.99/mo) and formal Developer Profile application approval.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "GATED",
        "main_blocker": "Requires registered Amazon Professional seller account, AWS IAM setup, and Amazon Developer Profile approval.",
        "evidence": [
            {
                "url": "https://developer-docs.amazon.com/sp-api/docs/authorizing-selling-partner-api-applications",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "SP-API OAuth with LWA and AWS IAM Signature authorization",
                "title": "Amazon SP-API Authorization Guide"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Complex dual authorization involving Login with Amazon (LWA) OAuth and AWS Signature Version 4."
    },
    {
        "id": 50,
        "app_name": "fanbasis",
        "category": "Ecommerce",
        "description": "Fan engagement and creator monetization marketplace platform",
        "auth_methods": ["Unknown"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "No public developer portal or API documentation published.",
        "api_type": "None",
        "api_surface_breadth": "Unknown",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "BLOCKED",
        "main_blocker": "No documented public REST API or developer portal exists for third-party integration.",
        "evidence": [
            {
                "url": "https://fanbasis.com",
                "source_type": "DEVELOPER_PORTAL",
                "claim_supported": "Website check confirms absence of developer docs / API program",
                "title": "Fanbasis Homepage"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Consumer/creator portal without public developer documentation."
    },

    # 6. Data, SEO and Scraping
    {
        "id": 51,
        "app_name": "DataForSEO",
        "category": "Data, SEO and Scraping",
        "description": "API provider for SEO, SERP scraping, keyword data, and backlinks",
        "auth_methods": ["Basic", "API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free account includes $1 test balance with immediate API credentials upon registration.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.dataforseo.com/v3/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v3 docs and HTTP Basic auth credentials",
                "title": "DataForSEO API v3 Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "HTTP Basic auth with API login and password; massive endpoint catalog."
    },
    {
        "id": 52,
        "app_name": "SE Ranking",
        "category": "Data, SEO and Scraping",
        "description": "All-in-one SEO analysis, rank tracking, and site audit platform",
        "auth_methods": ["API Key"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "API access is restricted to paid Pro or Business plans ($80+/month).",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "API is gated behind paid Pro/Business subscription plans; no free developer tier.",
        "evidence": [
            {
                "url": "https://seranking.com/api.html",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "API documentation and plan availability requirement",
                "title": "SE Ranking API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Bearer token API key passed in Authorization header for paid accounts."
    },
    {
        "id": 53,
        "app_name": "Ahrefs",
        "category": "Data, SEO and Scraping",
        "description": "SEO toolset for backlink research, keyword analysis, and rank tracking",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "API v3 requires paid Enterprise plan or dedicated API unit credits add-on.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "API v3 access requires high-tier paid subscription with API units billing.",
        "evidence": [
            {
                "url": "https://ahrefs.com/api/documentation",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "API v3 documentation and API consumption unit pricing model",
                "title": "Ahrefs API v3 Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well designed v3 REST API with OpenAPI spec, but high commercial paywall."
    },
    {
        "id": 54,
        "app_name": "MrScraper",
        "category": "Data, SEO and Scraping",
        "description": "Visual web scraper and automated website data extraction tool",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes free monthly scraping credits and immediate API token.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.mrscraper.com/api-reference",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs and Bearer token auth",
                "title": "MrScraper API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Clean REST API to trigger scrapers, download results, and manage workflows."
    },
    {
        "id": 55,
        "app_name": "Apify",
        "category": "Data, SEO and Scraping",
        "description": "Cloud platform for web scraping, browser automation, and Actors ecosystem",
        "auth_methods": ["Bearer Token", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes $5 monthly credit with immediate API token upon signup.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/apify/mcp-server-apify",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.apify.com/api/v2",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 docs and API token authentication",
                "title": "Apify API v2 Reference"
            },
            {
                "url": "https://github.com/apify/mcp-server-apify",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Apify MCP Server repository",
                "title": "Apify MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Outstanding agent integration target with rich Actors catalog and official MCP server."
    },
    {
        "id": 56,
        "app_name": "Firecrawl",
        "category": "Data, SEO and Scraping",
        "description": "API service that crawls websites and converts them into LLM-ready markdown",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan provides 500 scrape credits with instant API key at firecrawl.dev.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/mendableai/firecrawl-mcp-server",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.firecrawl.dev/api-reference/introduction",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, /scrape, /crawl, and /map endpoints",
                "title": "Firecrawl API Reference"
            },
            {
                "url": "https://github.com/mendableai/firecrawl-mcp-server",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Firecrawl MCP Server",
                "title": "Firecrawl MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Purpose-built for AI agents with fast markdown conversion and official MCP server."
    },
    {
        "id": 57,
        "app_name": "Bright Data",
        "category": "Data, SEO and Scraping",
        "description": "Web data platform offering proxy networks, scraping browsers, and structured datasets",
        "auth_methods": ["Bearer Token"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Free trial balance provided upon signup; API tokens generated in User Settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.brightdata.com/api-reference",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference for Web Scraper and Scraping Browser",
                "title": "Bright Data API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Massive infrastructure covering proxies, scraping browsers, and web unlocker APIs."
    },
    {
        "id": 58,
        "app_name": "Sherlock",
        "category": "Data, SEO and Scraping",
        "description": "Open-source OSINT command-line tool to hunt social media accounts by username",
        "auth_methods": ["None"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Open-source Python CLI tool with no registration, auth, or SaaS account required.",
        "api_type": "CLI Only",
        "api_surface_breadth": "Specialized / Single-purpose",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/sherlock-project/sherlock",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Standalone CLI tool rather than a hosted REST API; agent must execute via local CLI subprocess wrapper.",
        "evidence": [
            {
                "url": "https://github.com/sherlock-project/sherlock",
                "source_type": "GITHUB_REPO",
                "claim_supported": "CLI usage, arguments, and open-source license",
                "title": "Sherlock Project GitHub"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Not a cloud API; requires container/subprocess execution wrapper."
    },
    {
        "id": 59,
        "app_name": "Waterfall.io",
        "category": "Data, SEO and Scraping",
        "description": "B2B company and contact data intelligence waterfall enrichment platform",
        "auth_methods": ["API Key"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "B2B data provider requiring enterprise sales contract and customized enrichment credits.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "Gated B2B data vendor requiring sales consultation and paid contract.",
        "evidence": [
            {
                "url": "https://waterfall.io",
                "source_type": "DEVELOPER_PORTAL",
                "claim_supported": "Enterprise contact gating and enrichment API overview",
                "title": "Waterfall.io Platform Overview"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Contact enrichment API accessible exclusively via contracted client keys."
    },
    {
        "id": 60,
        "app_name": "Clay",
        "category": "Data, SEO and Scraping",
        "description": "AI-powered data enrichment and automated outbound sales platform",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan (100 credits) provides immediate Webhook and API key access under workspace settings.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://clay.com/docs",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "HTTP API documentation and webhook automation",
                "title": "Clay Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Easy to integrate for outbound prospect enrichment tables via webhooks and REST endpoints."
    },

    # 7. Developer, Infra and Data platforms
    {
        "id": 61,
        "app_name": "GitHub",
        "category": "Developer, Infra and Data platforms",
        "description": "Cloud Git repository hosting, code collaboration, CI/CD, and developer platform",
        "auth_methods": ["Bearer Token", "OAuth2", "Basic"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account enables instant Personal Access Tokens (Fine-grained & Classic) and GitHub App creation.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers/tree/main/src/github",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.github.com/en/rest",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and PAT authentication",
                "title": "GitHub REST API Documentation"
            },
            {
                "url": "https://github.com/modelcontextprotocol/servers/tree/main/src/github",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official GitHub MCP Server repository",
                "title": "Official GitHub MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "World-class API surface with official MCP server; support for fine-grained permissions."
    },
    {
        "id": 62,
        "app_name": "Vercel",
        "category": "Developer, Infra and Data platforms",
        "description": "Frontend cloud platform for static and serverless web deployment",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free Hobby plan includes immediate Personal Access Token generation in Account Settings.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://vercel.com/docs/rest-api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 reference, deployments, projects, and Bearer token auth",
                "title": "Vercel REST API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Clean REST API covering projects, deployments, domains, and environment variables."
    },
    {
        "id": 63,
        "app_name": "Netlify",
        "category": "Developer, Infra and Data platforms",
        "description": "Web hosting and serverless backend platform for web applications",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free Starter plan allows generating Personal Access Tokens immediately in user profile.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.netlify.com/api/get-started/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and Personal Access Token auth",
                "title": "Netlify API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "OpenAPI-based REST API with granular management over sites, builds, and DNS."
    },
    {
        "id": 64,
        "app_name": "Cloudflare",
        "category": "Developer, Infra and Data platforms",
        "description": "Global cloud network platform providing DNS, CDN, DDoS protection, and edge workers",
        "auth_methods": ["Bearer Token", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account enables creating scoped API Tokens in My Profile -> API Tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/cloudflare/mcp-server-cloudflare",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.cloudflare.com/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v4 docs and scoped API token authorization",
                "title": "Cloudflare API Documentation"
            },
            {
                "url": "https://github.com/cloudflare/mcp-server-cloudflare",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Cloudflare MCP Server repository",
                "title": "Cloudflare MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Extensive API surface with official MCP server for AI edge operations."
    },
    {
        "id": 65,
        "app_name": "Supabase",
        "category": "Developer, Infra and Data platforms",
        "description": "Open-source Firebase alternative built on PostgreSQL with realtime auth and storage",
        "auth_methods": ["API Key", "Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free tier provides instant API keys (anon & service_role) and Management API tokens.",
        "api_type": "REST & GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/supabase-community/supabase-mcp",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://supabase.com/docs/guides/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "PostgREST auto-generated REST API and Management API",
                "title": "Supabase API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Both PostgREST auto-generated table REST/GraphQL APIs and Platform Management REST API."
    },
    {
        "id": 66,
        "app_name": "Neo4j",
        "category": "Developer, Infra and Data platforms",
        "description": "Graph database management system and knowledge graph analytics engine",
        "auth_methods": ["Basic", "Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Neo4j AuraDB offers a free instance with immediate database connection credentials and Query API.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/neo4j-contrib/mcp-neo4j",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://neo4j.com/docs/http-api/current/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Neo4j Transactional HTTP API documentation and Basic Auth",
                "title": "Neo4j HTTP API Reference"
            },
            {
                "url": "https://github.com/neo4j-contrib/mcp-neo4j",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Neo4j MCP Server",
                "title": "Neo4j MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Accessible via both Bolt binary protocol and standard HTTP Transactional REST API."
    },
    {
        "id": 67,
        "app_name": "Snowflake",
        "category": "Developer, Infra and Data platforms",
        "description": "Cloud data warehouse and analytical compute platform",
        "auth_methods": ["Bearer Token", "OAuth2", "Custom / HMAC"],
        "credential_access": "TRIAL",
        "credential_access_reason": "30-day free trial ($400 credits) allows generating Key-Pair authentication and SQL API tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/snowflake-labs/mcp-snowflake",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.snowflake.com/en/developer-guide/sql-api/index",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Snowflake SQL REST API and Key Pair JWT authentication",
                "title": "Snowflake SQL API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "SQL REST API executes analytical queries using RSA key-pair signed JWT Bearer tokens."
    },
    {
        "id": 68,
        "app_name": "MongoDB Atlas",
        "category": "Developer, Infra and Data platforms",
        "description": "Managed cloud NoSQL database platform on AWS, Azure, and GCP",
        "auth_methods": ["Custom / HMAC", "Bearer Token", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free M0 cluster tier allows creating Organization/Project API Keys (Public/Private digest auth) immediately.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://www.mongodb.com/docs/atlas/reference/api-resources-spec/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Atlas Administration REST API and HTTP Digest auth",
                "title": "MongoDB Atlas Admin API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Uses HTTP Digest authentication (Public Key / Private Key) for cluster management REST API."
    },
    {
        "id": 69,
        "app_name": "Datadog",
        "category": "Developer, Infra and Data platforms",
        "description": "Observability, monitoring, security, and log analytics platform for cloud apps",
        "auth_methods": ["API Key"],
        "credential_access": "TRIAL",
        "credential_access_reason": "14-day free trial allows creating DD-API-KEY and DD-APPLICATION-KEY instantly.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.datadoghq.com/api/latest/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, metrics, logs, monitors, and dual header auth",
                "title": "Datadog API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires DD-API-KEY and DD-APPLICATION-KEY headers on all management calls."
    },
    {
        "id": 70,
        "app_name": "Sentry",
        "category": "Developer, Infra and Data platforms",
        "description": "Application performance monitoring and error tracking platform for developers",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Developer free tier allows generating User Auth Tokens in Account -> API -> User Auth Tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/getsentry/sentry-mcp",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.sentry.io/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, issues, events, projects, and Bearer token auth",
                "title": "Sentry API Documentation"
            },
            {
                "url": "https://github.com/getsentry/sentry-mcp",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Official Sentry MCP Server repository",
                "title": "Sentry MCP Server"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well documented REST API with official MCP server for autonomous error debugging."
    },

    # 8. Productivity and Project Management
    {
        "id": 71,
        "app_name": "Notion",
        "category": "Productivity and Project Management",
        "description": "Connected workspace for notes, docs, project management, and knowledge bases",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account enables creating Internal Integrations and getting API Secrets at notion.so/my-integrations.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers/tree/main/src/notion",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.notion.com/reference/intro",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, pages, databases, blocks, and Bearer auth",
                "title": "Notion API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard Bearer authorization header with Notion-Version header (e.g. 2022-06-28)."
    },
    {
        "id": 72,
        "app_name": "Airtable",
        "category": "Productivity and Project Management",
        "description": "Low-code relational database and collaborative spreadsheet platform",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan includes Personal Access Tokens (PATs) generated in developer hub with granular scopes.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://airtable.com/developers/web/api/introduction",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Web API reference, records, tables, and PAT authentication",
                "title": "Airtable Web API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Extremely popular toolkit integration with OpenAPI-compliant schema generation per base."
    },
    {
        "id": 73,
        "app_name": "Linear",
        "category": "Productivity and Project Management",
        "description": "Issue tracking and project management tool built for high-velocity software teams",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan allows creating Personal API Keys immediately under Account -> Security & Access.",
        "api_type": "GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/jerhadf/linear-mcp-server",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.linear.app/docs/graphql/working-with-the-graphql-api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "GraphQL API docs and Personal API key auth",
                "title": "Linear GraphQL API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Premier GraphQL developer experience with comprehensive queries, mutations, and webhooks."
    },
    {
        "id": 74,
        "app_name": "Jira",
        "category": "Productivity and Project Management",
        "description": "Agile project management and issue tracking tool for enterprise software teams (Atlassian)",
        "auth_methods": ["Basic", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free Cloud tier (up to 10 users) provides instant API Token generation via id.atlassian.com.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.atlassian.com/cloud/jira/platform/rest/v3/intro/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Jira Cloud REST API v3 and API token basic auth",
                "title": "Jira Cloud REST API v3"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Uses HTTP Basic auth (Email + API token) or OAuth 2.0 (3LO) tokens."
    },
    {
        "id": 75,
        "app_name": "Asana",
        "category": "Productivity and Project Management",
        "description": "Work and project management platform to orchestrate team tasks and goals",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Personal Access Tokens can be generated immediately for free under Developer App console.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developers.asana.com/docs/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, tasks, projects, stories, and Bearer auth",
                "title": "Asana Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Mature REST API with complete CRUD across tasks, projects, portfolios, and webhooks."
    },
    {
        "id": 76,
        "app_name": "Monday.com",
        "category": "Productivity and Project Management",
        "description": "Work OS platform for building workflow management apps and tracking projects",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan / 14-day trial provides API token in Developer -> My Access Tokens.",
        "api_type": "GraphQL",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.monday.com/api-reference/docs/introduction",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "GraphQL API reference and API Token header authentication",
                "title": "Monday.com API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Full GraphQL API with authorization token passed directly in Authorization header."
    },
    {
        "id": 77,
        "app_name": "ClickUp",
        "category": "Productivity and Project Management",
        "description": "All-in-one productivity platform for tasks, docs, chat, and goal tracking",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free Forever plan allows creating Personal API Keys in User Settings -> Apps.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://clickup.com/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 docs and Personal API Key authentication",
                "title": "ClickUp API v2 Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "REST API v2 with comprehensive endpoints for spaces, folders, lists, and tasks."
    },
    {
        "id": 78,
        "app_name": "Coda",
        "category": "Productivity and Project Management",
        "description": "All-in-one collaborative doc format that combines documents and spreadsheets",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account enables creating API Tokens under Account Settings -> API Tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://coda.io/developers/apis/v1",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v1 docs, doc manipulation, and Bearer token auth",
                "title": "Coda API v1 Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well structured REST API v1 for programmatic doc, page, table, and row operations."
    },
    {
        "id": 79,
        "app_name": "Smartsheet",
        "category": "Productivity and Project Management",
        "description": "Enterprise dynamic work management and spreadsheet collaboration platform",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "30-day free trial allows generating Personal Access Tokens in Personal Settings -> API Access.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://smartsheet.redoc.ly/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2.0 reference and Bearer token auth",
                "title": "Smartsheet API v2.0 Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Standard Bearer authorization header with broad sheet and report operations."
    },
    {
        "id": 80,
        "app_name": "Harvest",
        "category": "Productivity and Project Management",
        "description": "Time tracking, invoicing, and project expense management software",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "TRIAL",
        "credential_access_reason": "30-day free trial allows creating Personal Access Tokens with Account ID header.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://help.getharvest.com/api-v2/introduction/overview/general/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API v2 docs, Harvest-Account-Id, and Bearer token auth",
                "title": "Harvest API v2 Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires Authorization Bearer token plus Harvest-Account-Id header."
    },

    # 9. Finance and Fintech
    {
        "id": 81,
        "app_name": "Stripe",
        "category": "Finance and Fintech",
        "description": "Global financial infrastructure and online payment processing platform",
        "auth_methods": ["Bearer Token", "OAuth2", "API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Instant self-serve test mode provides full test API keys without business verification or credit card.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://github.com/stripe/agent-toolkit",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://stripe.com/docs/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, test keys, and Bearer authorization",
                "title": "Stripe API Reference"
            },
            {
                "url": "https://github.com/stripe/agent-toolkit",
                "source_type": "GITHUB_REPO",
                "claim_supported": "Stripe Agent Toolkit and MCP server",
                "title": "Stripe Agent Toolkit & MCP"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "The benchmark for developer experience; official Stripe Agent Toolkit and MCP server available."
    },
    {
        "id": 82,
        "app_name": "Plaid",
        "category": "Finance and Fintech",
        "description": "Financial data network connecting consumer bank accounts to fintech applications",
        "auth_methods": ["API Key", "Custom / HMAC"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free sandbox development environment provides 100 test items and instant client_id / secret.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://plaid.com/docs/api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API docs, PLAID-CLIENT-ID / PLAID-SECRET auth, and sandbox keys",
                "title": "Plaid API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Sandbox tier enables end-to-end testing of bank connection and transaction enrichment flows."
    },
    {
        "id": 83,
        "app_name": "Binance",
        "category": "Finance and Fintech",
        "description": "Cryptocurrency exchange platform for spot, futures, and margin trading",
        "auth_methods": ["API Key", "Custom / HMAC"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account / Spot Testnet allows creating API Keys and HMAC-SHA256 secrets immediately.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://binance-docs.github.io/apidocs/spot/en/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Spot REST API reference and HMAC SHA256 signature auth",
                "title": "Binance Spot API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Signed requests require X-MBX-APIKEY header and timestamped HMAC-SHA256 query signatures."
    },
    {
        "id": 84,
        "app_name": "Paygent Connect",
        "category": "Finance and Fintech",
        "description": "Japanese electronic payment service gateway (powered by NMI payment infrastructure)",
        "auth_methods": ["Basic", "API Key"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Requires corporate merchant underwriting, merchant agreement, and private gateway credentials.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "No self-serve developer sandbox; requires Japanese merchant underwriting and partner agreement.",
        "evidence": [
            {
                "url": "https://www.nmi.com/solutions/paygent",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Merchant gateway requirements and partner infrastructure",
                "title": "Paygent Gateway Overview"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Strict Japanese financial compliance and merchant gateway contract required."
    },
    {
        "id": 85,
        "app_name": "iPayX",
        "category": "Finance and Fintech",
        "description": "Enterprise electronic bill presentment and payment processing platform for healthcare & utilities",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "Healthcare and municipal utility payment gateway requiring formal institutional contract.",
        "api_type": "REST",
        "api_surface_breadth": "Minimal (<10 endpoints / Read-only)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "Private institutional payment gateway requiring municipal/healthcare procurement contract.",
        "evidence": [
            {
                "url": "https://ipayx.ai/docs",
                "source_type": "DEVELOPER_PORTAL",
                "claim_supported": "Institutional API docs and client certification requirements",
                "title": "iPayX Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Niche utility/healthcare billing gateway without self-serve onboarding."
    },
    {
        "id": 86,
        "app_name": "QuickBooks",
        "category": "Finance and Fintech",
        "description": "Small business accounting, bookkeeping, and payroll software (Intuit)",
        "auth_methods": ["OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Intuit Developer Portal provides free Sandbox accounts with pre-populated company data and OAuth2 keys.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.intuit.com/app/developer/qbo/docs/develop",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "QuickBooks Online Accounting API and OAuth2 standard flow",
                "title": "Intuit Developer QuickBooks API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "OAuth2 standard flow with developer sandbox company access."
    },
    {
        "id": 87,
        "app_name": "Xero",
        "category": "Finance and Fintech",
        "description": "Cloud-based small business accounting software for invoicing, banking, and inventory",
        "auth_methods": ["OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free developer account allows creating OAuth2 apps with Demo Company sandbox data.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://developer.xero.com/documentation/api/accounting/overview",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Accounting API reference, PKCE OAuth2 flow, and xero-tenant-id header",
                "title": "Xero API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Requires Authorization Bearer token plus xero-tenant-id header."
    },
    {
        "id": 88,
        "app_name": "Brex",
        "category": "Finance and Fintech",
        "description": "Corporate card, spend management, and travel platform for high-growth companies",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "API access requires an active Brex corporate account (requires registered US corporation).",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Developer access requires an approved Brex corporate account (US business verification prerequisite).",
        "evidence": [
            {
                "url": "https://developer.brex.com/openapi/core_api/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Brex API reference, transactions, expenses, and User Token auth",
                "title": "Brex Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Well documented REST API; requires corporate business KYC to generate credentials."
    },
    {
        "id": 89,
        "app_name": "Ramp",
        "category": "Finance and Fintech",
        "description": "Corporate card, expense management, vendor bill pay, and spend automation platform",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "Developer API keys require an active Ramp corporate account (US registered entity underwriting).",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Requires approved Ramp corporate customer account to access Developer Settings and API keys.",
        "evidence": [
            {
                "url": "https://docs.ramp.com/developer-api/getting-started",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Developer API docs, OAuth2 client credentials, and card controls",
                "title": "Ramp Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "High quality REST API with OAuth2 and client credentials for spend management automation."
    },
    {
        "id": 90,
        "app_name": "PitchBook",
        "category": "Finance and Fintech",
        "description": "Financial data and market intelligence platform for VC, PE, and M&A markets",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "High-tier institutional financial market data vendor requiring 5-figure enterprise contract.",
        "api_type": "REST",
        "api_surface_breadth": "Broad (Full CRUD / 50+ endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "Enterprise commercial gating ($20k+/yr contract required); no public self-serve developer tier.",
        "evidence": [
            {
                "url": "https://pitchbook.com/products/integrations/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Research API overview and enterprise client access model",
                "title": "PitchBook API Overview"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Comprehensive private market data, but strictly gated behind enterprise sales agreements."
    },

    # 10. AI, Research and Media-native
    {
        "id": 91,
        "app_name": "NotebookLM",
        "category": "AI, Research and Media-native",
        "description": "Google AI research assistant and source-grounded notebook environment",
        "auth_methods": ["OAuth2", "Bearer Token"],
        "credential_access": "TRIAL",
        "credential_access_reason": "Consumer NotebookLM has no public API; enterprise source-grounding is accessed via Google Cloud Gemini Vertex AI.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Consumer web app lacks standalone public REST API; integration requires Vertex AI Search & Conversation API.",
        "evidence": [
            {
                "url": "https://cloud.google.com/vertex-ai/generative-ai/docs/multimodal/ground-gemini",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Vertex AI Search grounding API documentation and GCP OAuth2",
                "title": "Google Cloud Vertex AI Grounding Docs"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Grounding capabilities accessible via Google Cloud Vertex AI API with GCP Service Account credentials."
    },
    {
        "id": 92,
        "app_name": "Otter AI",
        "category": "AI, Research and Media-native",
        "description": "AI meeting assistant for transcription, live notes, and automated meeting summaries",
        "auth_methods": ["Bearer Token", "OAuth2"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "Third-party API integrations and Otter MCP Server require an active Otter Business or Enterprise plan.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://help.otter.ai/",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Official meeting integration & MCP server require paid Otter Business/Enterprise workspace.",
        "evidence": [
            {
                "url": "https://help.otter.ai/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Otter API integrations, meeting summaries, and workspace access tiers",
                "title": "Otter.ai Help Center"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Official MCP server and API integrations supported for paid business accounts."
    },
    {
        "id": 93,
        "app_name": "Fathom",
        "category": "AI, Research and Media-native",
        "description": "AI meeting recorder and transcription assistant for Zoom, Google Meet, and Teams",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free account includes webhook triggers; Team edition provides instant API Key in settings.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://fathom.video/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API, webhook events for meeting completion, and Bearer auth",
                "title": "Fathom API Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Provides webhooks and REST endpoints to fetch meeting transcripts, summaries, and action items."
    },
    {
        "id": 94,
        "app_name": "Consensus",
        "category": "AI, Research and Media-native",
        "description": "AI search engine for scientific research papers and peer-reviewed studies",
        "auth_methods": ["OAuth2", "API Key"],
        "credential_access": "CONTACT_SALES",
        "credential_access_reason": "API is in private beta; access requires submitting the developer partner application form.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "GATED",
        "main_blocker": "Private beta developer program; API credentials require partner application review.",
        "evidence": [
            {
                "url": "https://consensus.app",
                "source_type": "DEVELOPER_PORTAL",
                "claim_supported": "API partner application form and scientific search access model",
                "title": "Consensus Academic AI"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "High quality academic search engine; API access currently gated behind partner request."
    },
    {
        "id": 95,
        "app_name": "Reducto",
        "category": "AI, Research and Media-native",
        "description": "Document parsing and layout extraction API optimized for complex PDFs, tables, and LLM RAG",
        "auth_methods": ["Bearer Token"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free trial tier with free document credits upon signup at reducto.ai.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://docs.reducto.ai/api-reference/introduction",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, /parse, /extract, and Bearer token auth",
                "title": "Reducto API Reference"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Modern developer portal with fast PDF-to-markdown parsing APIs for agent pipelines."
    },
    {
        "id": 96,
        "app_name": "Devin",
        "category": "AI, Research and Media-native",
        "description": "Autonomous AI software engineering agent platform by Cognition",
        "auth_methods": ["Bearer Token", "API Key"],
        "credential_access": "PAID_REQUIRED",
        "credential_access_reason": "Requires active Devin customer subscription / enterprise seat to generate API tokens.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "Official MCP",
        "mcp_evidence": "https://docs.devin.ai/mcp",
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "Requires active Devin subscription / account seat to access official MCP and session APIs.",
        "evidence": [
            {
                "url": "https://docs.devin.ai/",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "Devin API docs, session creation, and Official MCP server guide",
                "title": "Devin Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Supports official MCP server to invoke Devin sessions programmatically from other agents."
    },
    {
        "id": 97,
        "app_name": "higgsfield",
        "category": "AI, Research and Media-native",
        "description": "AI video generation and diffusion model creation suite for creators and developers",
        "auth_methods": ["API Key", "Bearer Token"],
        "credential_access": "TRIAL",
        "credential_access_reason": "CLI download and signup at higgsfield.ai/cli provides developer trial token.",
        "api_type": "CLI Only",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "BUILDABLE_WITH_CAVEAT",
        "main_blocker": "CLI-centric developer interface; requires CLI wrapper or direct video generation endpoint integration.",
        "evidence": [
            {
                "url": "https://higgsfield.ai/cli",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "CLI documentation, model training, and video generation commands",
                "title": "Higgsfield CLI Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Focused CLI interface for training and video inference pipelines."
    },
    {
        "id": 98,
        "app_name": "Mermaid CLI",
        "category": "AI, Research and Media-native",
        "description": "Command-line tool for generating diagram images from text-based Mermaid definitions",
        "auth_methods": ["None"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Open-source Node.js package (@mermaid-js/mermaid-cli); no auth, signup, or keys required.",
        "api_type": "CLI Only",
        "api_surface_breadth": "Specialized / Single-purpose",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://github.com/mermaid-js/mermaid-cli",
                "source_type": "GITHUB_REPO",
                "claim_supported": "CLI syntax, options, and open-source npm package documentation",
                "title": "Mermaid CLI GitHub"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Zero-auth CLI utility; perfect for agent-callable diagram rendering skills."
    },
    {
        "id": 99,
        "app_name": "YouTube Transcript",
        "category": "AI, Research and Media-native",
        "description": "API service for fetching multi-language subtitles and transcripts from YouTube video URLs",
        "auth_methods": ["API Key"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free trial with free requests upon registration at transcriptapi.com.",
        "api_type": "REST",
        "api_surface_breadth": "Minimal (<10 endpoints / Read-only)",
        "mcp_status": "Community MCP",
        "mcp_evidence": "https://github.com/modelcontextprotocol/servers",
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://transcriptapi.com",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API documentation and API Key authentication",
                "title": "YouTube Transcript API"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "Focused single-purpose REST API for fetching full YouTube video transcripts."
    },
    {
        "id": 100,
        "app_name": "Grain",
        "category": "AI, Research and Media-native",
        "description": "AI meeting recorder, automated note taker, and conversation intelligence platform",
        "auth_methods": ["API Key", "OAuth2"],
        "credential_access": "SELF_SERVE",
        "credential_access_reason": "Free plan allows generating API keys and webhook secrets under Workspace Settings -> Integrations.",
        "api_type": "REST",
        "api_surface_breadth": "Moderate (Core objects / 10-50 endpoints)",
        "mcp_status": "None Found",
        "mcp_evidence": None,
        "buildability": "READY",
        "main_blocker": None,
        "evidence": [
            {
                "url": "https://grain.com/docs/api",
                "source_type": "OFFICIAL_DOCS",
                "claim_supported": "REST API reference, meeting summaries, recordings, and API Key auth",
                "title": "Grain Developer Documentation"
            }
        ],
        "confidence": "HIGH",
        "research_notes": "REST API and webhooks for accessing automated meeting notes, highlights, and recordings."
    }
]
