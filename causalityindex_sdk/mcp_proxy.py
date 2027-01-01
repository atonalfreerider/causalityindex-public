"""Thin public MCP v2 stdio proxy forwarding tool calls to the hosted CausalityIndex API."""
from __future__ import annotations

import os
from typing import Any

from mcp.server.mcpserver import MCPServer

from .client import CausalityIndexClient


def create_remote_mcp_proxy(client: CausalityIndexClient | None = None) -> MCPServer:
    cli = client or CausalityIndexClient()
    mcp = MCPServer(
        name="causalityindex",
        title="CausalityIndex — Probabilistic Cause-Effect & Story-Shield Proxy",
        version="1.2.0",
        description=(
            "Thin remote MCP client for CausalityIndex: calibrated base-rate forecasts, 291 executable "
            "causality laws, supply-halt counterfactuals, Story-Shield market/CEO debiasing, and "
            "SHA-256 verifiable public benchmarks."
        ),
    )

    @mcp.tool(name="forecast_series", description="Fetch calibrated p10/p50/p90 base-rate forecast and SHA-256 provenance from CausalityIndex.")
    def forecast_series(series_id: str, horizon: str | None = None) -> dict[str, Any]:
        return cli.forecast(series_id=series_id, horizon=horizon)

    @mcp.tool(name="evaluate_law", description="Execute one of 291 empirical causality laws with grade and measured empirical miss.")
    def evaluate_law(law_id: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        return cli.evaluate_law(law_id=law_id, params=params)

    @mcp.tool(name="supply_halt_impact", description="Run 36-month supply-chain halt counterfactual with directional harm signal and optional private graph overlay.")
    def supply_halt_impact(node_or_region: str, duration_months: int = 36, custom_graph: dict[str, Any] | None = None) -> dict[str, Any]:
        return cli.supply_halt_impact(node_or_region=node_or_region, duration_months=duration_months, custom_graph=custom_graph)

    @mcp.tool(name="debias_market", description="Break the Story Shield on any Kalshi/Polymarket probability using CausalityIndex cognitive-bias laws, Twitter hype vs physical confirmation, and cross-venue anchors.")
    def debias_market(
        title: str,
        raw_yes_prob: float,
        venue: str = "polymarket",
        days_to_resolution: float = 30.0,
        partisan_trader_skew: float = 0.0,
        twitter_hype_score: float = 0.0,
        physical_confirmation: float = 0.0,
        cross_venue_prob: float | None = None,
    ) -> dict[str, Any]:
        return cli.debias_market(
            title=title,
            raw_yes_prob=raw_yes_prob,
            venue=venue,
            days_to_resolution=days_to_resolution,
            partisan_trader_skew=partisan_trader_skew,
            twitter_hype_score=twitter_hype_score,
            physical_confirmation=physical_confirmation,
            cross_venue_prob=cross_venue_prob,
        )

    @mcp.tool(name="discount_ceo_claim", description="Separate operational directional truth from Story-Shield optimism lag on a CEO/founder claim.")
    def discount_ceo_claim(speaker: str, claim_text: str, stated_horizon_months: float | None = None, stated_prob: float = 0.80) -> dict[str, Any]:
        return cli.discount_ceo_claim(
            speaker=speaker,
            claim_text=claim_text,
            stated_horizon_months=stated_horizon_months,
            stated_prob=stated_prob,
        )

    @mcp.tool(name="benchmark_leaderboard", description="Inspect live SHA-256 verifiable 6-suite predictive benchmark & misses-first calibration scorecard.")
    def benchmark_leaderboard() -> dict[str, Any]:
        return cli.benchmark_leaderboard()

    return mcp


def main() -> None:
    url = os.environ.get("CAUSALITYINDEX_API_URL", "https://api.causalityindex.com")
    key = os.environ.get("CAUSALITYINDEX_API_KEY", "")
    create_remote_mcp_proxy(CausalityIndexClient(base_url=url, api_key=key)).run(transport="stdio")


if __name__ == "__main__":
    main()
