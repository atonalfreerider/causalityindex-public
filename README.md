# CausalityIndex

> **Break the Story Shield — Truth Lies in the Causality Laws.**

Agent-ready Python SDK, Model Context Protocol (MCP) proxy, API discovery manifests, public out-of-sample benchmarks, and SHA-256 pre-registered forecast commitments for **CausalityIndex** (`https://api.causalityindex.com`).

## What CausalityIndex Provides
- **Calibrated Base-Rate Forecasts:** `p10/p50/p90` intervals across `600+` tracked macro, technology, and entity series (`0.86–0.91×` naive baseline error; `75–85%` empirical capture on 80% intervals).
- **291 Executable Empirical Laws:** Deterministic law evaluation across 18 eras (physics, biology, economics, and AI) with explicit grades (`law | rule | model | conjecture | fell`) and measured empirical misses.
- **Supply-Chain Shock Counterfactuals:** 36-month shortage and substitution simulation across `152` global supply-chain nodes with optional custom dependency overlays (`18/21` directional harm backtest).
- **Market & Forecast Signal Calibration:** Separates narrative noise from structural causality on prediction-market odds and public executive timelines.
- **Predictive Storylines & Law Discovery:** `36` True-Desire / True-Fear predictive storylines, `165` empirically graded ideas (`25` strong, `7` outright refuted), `14` candidate causal laws under review, and `40` SHA-256-locked 2027–2029 predictions ([`benchmarks/STORYLINES.md`](benchmarks/STORYLINES.md)).
- **Verifiable Epistemic Honesty:** Every response includes `epistemic_status`, `beats_naive`, and `known_blindspots`, backed by cryptographically pre-registered forecast manifests under [`commitments/`](commitments/) and a [Misses-First Benchmark Leaderboard](benchmarks/LEADERBOARD.md).

## Quickstart for Agents & Developers

### 1. Connect via MCP (Recommended)
- **Streamable HTTP:** `https://api.causalityindex.com/mcp`
- **Local stdio proxy:**
  ```bash
  pip install -e .
  causalityindex-mcp
  ```
  Configure `CAUSALITYINDEX_API_URL` (default `https://api.causalityindex.com`) and optional `CAUSALITYINDEX_API_KEY`.

### 2. Call via Python SDK
```python
from causalityindex_sdk import CausalityIndexClient

client = CausalityIndexClient(
    base_url="https://api.causalityindex.com",
    api_key="...",  # optional for open discovery tier
)

# Check verified public benchmark metrics
print(client.benchmark_leaderboard())

# Fetch a calibrated base-rate forecast
print(client.forecast("metr-50-nov"))

# Evaluate a market probability against structural base rates
print(client.debias_market(
    title="Will Strait of Hormuz close before July 2027?",
    raw_yes_prob=0.40,
    venue="polymarket",
    days_to_resolution=30,
))
```

### 3. Independently Verify SHA-256 Forecast Commitments
Zero external dependencies required:
```bash
python3 scripts/verify_commitments.py
```

## Agent Discovery Endpoints
- `GET https://api.causalityindex.com/llms.txt` — concise agent guide
- `GET https://api.causalityindex.com/llms-full.txt` — full schemas & sample responses
- `GET https://api.causalityindex.com/.well-known/agent.json` — A2A Agent Card
- `GET https://api.causalityindex.com/.well-known/openapi.json` — OpenAPI 3.1 specification
- `GET https://api.causalityindex.com/v1/catalog` — searchable index of valid IDs

## Repository Structure
- [`causalityindex_sdk/`](causalityindex_sdk/) — Python HTTPS client and MCP stdio proxy
- [`commitments/`](commitments/) — immutable SHA-256 pre-registered forecast registers & lock manifests
- [`benchmarks/`](benchmarks/) — reproducible out-of-sample benchmark report and [Misses-First Leaderboard](benchmarks/LEADERBOARD.md)
- [`discovery/`](discovery/) — static copies of `llms.txt`, `llms-full.txt`, `agent.json`, and `openapi.json`
- [`registry/server.json`](registry/server.json) — MCP Registry manifest (`io.github.atonalfreerider/causalityindex`)
- [`scripts/verify_commitments.py`](scripts/verify_commitments.py) — standalone SHA-256 verification utility
