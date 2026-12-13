"""Configurable JSON-over-HTTPS transport for authorized provider APIs."""
from __future__ import annotations
import json
import os
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import Request, urlopen

class HttpJsonAdapter:
    """Provider transport; endpoint and credentials are supplied by the operator."""
    def __init__(self, *, name: str, base_url_env: str, token_env: str,
                 capabilities: tuple[str, ...], timeout: float = 15.0):
        self.name, self.capabilities = name, capabilities
        self.base_url = os.getenv(base_url_env, "").strip()
        self.token = os.getenv(token_env, "").strip()
        self.timeout = timeout

    @property
    def configured(self) -> bool:
        return bool(self.base_url and self.token)

    def run(self, action: str, payload: dict) -> dict:
        if action not in self.capabilities:
            raise ValueError(f"Unsupported capability: {action}")
        if not self.configured:
            raise RuntimeError(f"{self.name} is not configured; set its URL and API token.")
        if not self.base_url.startswith("https://"):
            raise ValueError("Provider base URL must use HTTPS.")
        endpoint = urljoin(self.base_url.rstrip("/") + "/", action.replace("_", "/"))
        request = Request(endpoint, data=json.dumps(payload).encode("utf-8"),
            method="POST", headers={"Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json", "Accept": "application/json",
            "User-Agent": "UnifiedAgentSystem/0.2"})
        try:
            with urlopen(request, timeout=self.timeout) as response:
                parsed = json.loads(response.read().decode("utf-8"))
        except HTTPError as exc:
            raise RuntimeError(f"{self.name} returned HTTP {exc.code}") from None
        except (URLError, TimeoutError, json.JSONDecodeError) as exc:
            raise RuntimeError(f"{self.name} request failed: {type(exc).__name__}") from None
        if not isinstance(parsed, dict):
            raise TypeError(f"{self.name} response must be a JSON object")
        return parsed
