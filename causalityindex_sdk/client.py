"""Python HTTPS client for the CausalityIndex API."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any


class CausalityIndexClient:
    """Typed HTTPS client for the CausalityIndex REST API (https://api.causalityindex.com)."""

    def __init__(
        self,
        base_url: str | None = None,
        api_key: str | None = None,
        timeout: float = 15.0,
        transport: Any = None,
    ):
        self.base_url = (
            base_url or os.environ.get("CAUSALITYINDEX_API_URL") or "https://api.causalityindex.com"
        ).rstrip("/")
        self.api_key = api_key if api_key is not None else os.environ.get("CAUSALITYINDEX_API_KEY", "").strip()
        self.timeout = timeout
        self._transport = transport

    def _request(self, method: str, path: str, params: dict[str, Any] | None = None, body: dict[str, Any] | None = None) -> Any:
        url = f"{self.base_url}{path}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None}
            if clean:
                url = f"{url}?{urllib.parse.urlencode(clean)}"
        headers = {
            "Accept": "application/json",
            "User-Agent": "causalityindex-sdk/1.2.0",
        }
        if self.api_key:
            headers["X-API-Key"] = self.api_key
        data = None
        if body is not None:
            headers["Content-Type"] = "application/json"
            data = json.dumps(body).encode("utf-8")

        if self._transport is not None:
            return self._transport(method, url, headers, body)

        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def forecast(self, series_id: str, horizon: str | None = None) -> dict[str, Any]:
        return self._request("GET", f"/v1/forecast/{urllib.parse.quote(series_id, safe='')}", params={"horizon": horizon})

    def evaluate_law(self, law_id: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        return self._request("POST", f"/v1/laws/{urllib.parse.quote(law_id, safe='')}/evaluate", body={"params": params})

    def entity_outlook(self, entity_id: str) -> dict[str, Any]:
        return self._request("GET", f"/v1/entities/{urllib.parse.quote(entity_id, safe='')}")

    def causal_dependencies(self, node_id: str, depth: int = 2, direction: str = "both") -> dict[str, Any]:
        return self._request(
            "GET",
            f"/v1/causal/{urllib.parse.quote(node_id, safe='')}",
            params={"depth": depth, "direction": direction},
        )

    def supply_halt_impact(
        self, node_or_region: str, duration_months: int = 36, custom_graph: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        return self._request(
            "POST",
            "/v1/supply-halt",
            body={"node_or_region": node_or_region, "duration_months": duration_months, "custom_graph": custom_graph},
        )

    def upcoming_catalysts(self, start_date: str | None = None, end_date: str | None = None, domain: str | None = None) -> dict[str, Any]:
        return self._request("GET", "/v1/catalysts", params={"start_date": start_date, "end_date": end_date, "domain": domain})

    def debias_market(self, **payload: Any) -> dict[str, Any]:
        return self._request("POST", "/v1/markets/debias", body=payload)

    def discount_ceo_claim(self, **payload: Any) -> dict[str, Any]:
        return self._request("POST", "/v1/signals/ceo-discount", body=payload)

    def track_record(self) -> dict[str, Any]:
        return self._request("GET", "/v1/track-record")

    def benchmark_leaderboard(self) -> dict[str, Any]:
        return self._request("GET", "/v1/benchmark/leaderboard")

    def storylines(
        self,
        origin: str | None = None,
        domain: str | None = None,
        query: str | None = None,
        limit: int = 50,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/v1/storylines",
            params={"origin": origin, "domain": domain, "query": query, "limit": limit},
        )

    def law_gaps(self, status: str | None = None, era: str | None = None) -> dict[str, Any]:
        return self._request("GET", "/v1/storylines/law-gaps", params={"status": status, "era": era})

    def empirical_ideas(
        self,
        about: str | None = None,
        grade: str | None = None,
        query: str | None = None,
        limit: int = 50,
    ) -> dict[str, Any]:
        return self._request(
            "GET",
            "/v1/storylines/ideas",
            params={"about": about, "grade": grade, "query": query, "limit": limit},
        )
