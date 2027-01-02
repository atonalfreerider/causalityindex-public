"""Public repository tests: SHA-256 commitment verification, SDK client, MCP proxy, and public hygiene."""
from __future__ import annotations

import json
import re
from pathlib import Path

from causalityindex_sdk import CausalityIndexClient, create_remote_mcp_proxy
from scripts.verify_commitments import verify_all

FORBIDDEN_INTERNAL_PATTERNS = [
    r"mousetrap",
    r"nepenthes",
    r"iocaine",
    r"anubis",
    r"honeypot",
    r"honeytoken",
    r"tarpit",
    r"x-why2-pow",
    r"/v1/security/status",
    r"\bapify\b",
    r"\bmobius\b",
    r"typesafe.?jev",
    r"causalityindex-engine",
    r"owasp.?aisvs",
]


def test_all_public_sha256_commitments_verify() -> None:
    root = Path(__file__).resolve().parents[1]
    res = verify_all(root)
    assert res["all_commitments_verified"] is True


def test_public_benchmark_and_discovery_artifacts_present() -> None:
    root = Path(__file__).resolve().parents[1]
    rep = json.loads((root / "benchmarks" / "benchmark_report.json").read_text(encoding="utf-8"))
    assert len(rep["report_sha256"]) == 64
    s7 = rep["suites"]["7_storylines_empirical_ideas_and_law_discovery"]
    assert s7["storylines_total"] == 36
    assert s7["candidate_missing_laws_discovered"] == 14
    assert s7["y2_empirical_ideas_audited"] == 165
    st_pub = json.loads((root / "benchmarks" / "storylines_public.json").read_text(encoding="utf-8"))
    assert st_pub["counts"]["total_storylines"] == 36
    assert len(st_pub["predictions_commitment_sha256"]) == 64
    assert (root / "benchmarks" / "STORYLINES.md").exists()
    assert (root / "discovery" / "llms.txt").exists()
    assert (root / "discovery" / ".well-known" / "agent.json").exists()
    assert (root / "discovery" / ".well-known" / "openapi.json").exists()
    assert (root / "registry" / "server.json").exists()


def test_no_internal_security_or_architecture_leaks() -> None:
    root = Path(__file__).resolve().parents[1]
    files_to_scan = [
        root / "README.md",
        root / "pyproject.toml",
        root / "benchmarks" / "LEADERBOARD.md",
        root / "benchmarks" / "STORYLINES.md",
        root / "benchmarks" / "storylines_public.json",
        root / "benchmarks" / "benchmark_report.json",
        root / "discovery" / "llms.txt",
        root / "discovery" / "llms-full.txt",
        root / "discovery" / ".well-known" / "agent.json",
        root / "discovery" / ".well-known" / "openapi.json",
        root / "registry" / "server.json",
        root / "causalityindex_sdk" / "client.py",
        root / "causalityindex_sdk" / "mcp_proxy.py",
    ]
    pattern = re.compile("|".join(FORBIDDEN_INTERNAL_PATTERNS), re.IGNORECASE)
    for path in files_to_scan:
        text = path.read_text(encoding="utf-8")
        match = pattern.search(text)
        assert match is None, f"Internal term {match.group(0)!r} found in {path.relative_to(root)}"


def test_thin_sdk_client_and_mcp_proxy() -> None:
    captured = []

    def stub_transport(method, url, headers, body):
        captured.append((method, url, headers, body))
        return {"ok": True, "url": url}

    cli = CausalityIndexClient(base_url="https://api.causalityindex.com", api_key="ci_test_key", transport=stub_transport)
    res = cli.debias_market(title="Test", raw_yes_prob=0.65, twitter_hype_score=0.7, physical_confirmation=0.1)
    assert res["ok"] is True
    assert captured[0][0] == "POST"
    assert captured[0][1] == "https://api.causalityindex.com/v1/markets/debias"
    assert captured[0][2]["X-API-Key"] == "ci_test_key"

    mcp = create_remote_mcp_proxy(cli)
    assert mcp.name == "causalityindex"
