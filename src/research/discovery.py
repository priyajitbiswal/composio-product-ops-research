"""Discovery engine for fetching docs and validating live developer portal endpoints."""

import logging
from typing import Dict, Any, Optional
import httpx

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DocsDiscoveryEngine:
    """Discovers and inspects developer portal documentation."""

    def __init__(self, timeout: float = 10.0):
        self.timeout = timeout
        self.headers = {
            "User-Agent": "Composio-Research-Agent/1.0 (AI-Product-Ops-Research; +https://composio.dev)"
        }

    async def probe_endpoint(self, url: str) -> Dict[str, Any]:
        """Probes a documentation URL to verify accessibility."""
        try:
            async with httpx.AsyncClient(timeout=self.timeout, follow_redirects=True) as client:
                resp = await client.get(url, headers=self.headers)
                return {
                    "url": str(resp.url),
                    "status_code": resp.status_code,
                    "is_live": resp.status_code < 400,
                    "content_length": len(resp.content),
                    "content_type": resp.headers.get("content-type", ""),
                }
        except Exception as e:
            return {
                "url": url,
                "status_code": None,
                "is_live": False,
                "error": str(e),
            }
