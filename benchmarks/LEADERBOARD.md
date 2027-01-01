# CausalityIndex Public Predictive Benchmark & Leaderboard

*Snapshot SHA-256: `628a921127d999a665a694240141574c3de2d133423b1043ed23f2f62982d131` (see [`benchmark_report.json`](benchmark_report.json)).*

## Misses First (Honesty Audit)
- **Statistical Power:** At `n = 88` independent resolved 2026 contracts (`216` horizon observations), the contract-clustered 95% bootstrap CI on ΔBrier is `[-0.00665, +0.00394]` (`p = 0.569`). Directional edge and calibration improvement are positive, but a larger multi-quarter settled cohort (`300+` independent contracts) is required before claiming 95% statistical significance.
- **Kalshi Macro Strikes (`economics`, `n = 94`):** Raw market Brier `0.08637` vs. debiased `0.08761` (`+0.00124`). Bond/SOFR-arbitraged Fed/CPI strikes are already highly efficient; ECE improved (`0.0846 → 0.0698`), while rare macro surprises slightly penalize Brier.
- **Sports (`n = 43`):** Raw `0.05906` vs. debiased `0.05924` (`+0.00018`) — treated as efficient passthrough (`<= 21d`) per `arXiv:2609.12878`.
- **Single Biggest Misses (Unmodeled Partisan Skew Proof):** Polymarket's 2026 Brazilian presidential contracts priced Flávio Bolsonaro at `87.0%` and Lula at `12.5%` 14 days before Lula won. Without an external `partisan_trader_skew` or `cross_venue_prob` input, pure FLB amplified the skewed venue.
- **Causal Graph Links Alone:** Predicted shock direction only `53/100` on 71 past shocks (coin flip). Supply-halt magnitude median miss (`4.7 pts`) ties naive cost-share despite beating it on directional harm (`18/21` vs. `15/21`).

---

## Suite 1 — Zero-Look-Ahead 2026 Prediction-Market Replay (Polymarket v2 + Kalshi Candlesticks)

Pre-resolution prices sampled strictly at `timestamp <= (T_close - horizon)` across `30d`, `14d`, and `7d` horizons.

| Slice | Obs (Contracts) | Raw Market Brier | CausalityIndex Brier | Δ Brier | Raw → Debiased ECE |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Overall (Multi-Horizon)** | **216 (88)** | `0.10707` | **`0.10450`** | **`-0.00257` (-2.40%)** | `0.0903` → **`0.0669`** |
| **Independent 1-per-Contract** | **88 (88)** | `0.09323` | **`0.09199`** | **`-0.00125` (-1.34%)** | `0.1387` → **`0.0907`** |
| **Polymarket** | 154 (62) | `0.12127` | **`0.11700`** | **`-0.00427` (-3.52%)** | `0.1185` → **`0.0897`** |
| **Kalshi** | 62 (26) | **`0.07181`** | `0.07344` | `+0.00163` | `0.1165` → `0.1240` |
| **Politics** | 40 (14) | `0.12533` | **`0.11642`** | **`-0.00891` (-7.11%)** | `0.1754` → **`0.1401`** |
| **Geopolitics** | 25 (13) | `0.16812` | **`0.15841`** | **`-0.00971` (-5.78%)** | `0.3005` → **`0.2653`** |
| **Crypto** | 8 (3) | `0.18771` | **`0.17733`** | **`-0.01038` (-5.53%)** | `0.2609` → **`0.2260`** |
| **Horizon 30d / 14d / 7d** | 81 / 68 / 67 | — | — | **`-0.00418` / `-0.00264` / `-0.00057`** | — |

## Suites 2–5 — Historical Empirical Clocks, Technical Series, Supply Stops & CEO Promises
- **Historical Clocks (39):** Known constants & structural-form laws beat naive **`20/24` (`83.3%`)** vs. **`0/15` (`0.0%`)** for drift/chance.
- **Technical & Macro Time-Series:** `0.86×` naive across `50,627` forecasts (`3,893` series); `0.91×` naive across `565` H1-2027 cases (`80–85%` empirical capture on 80% intervals).
- **Supply-Chain Halts (21 historical stops):** **`18/21`** directional harm-vs-no-harm vs. `15/21` cost-share (`4.7 pt` magnitude tie).
- **CEO Promises (68 dated claims):** Chip CEOs **`10/15` (`66.7%`, `+1.0 mo` lag)** vs. Hyperscalers `7/15` (`+11.0 mo`), AI Labs `6/15` (`+2.0 mo`), Tesla `6/15` (`+6.5 mo`), Power `2/8` (`+2.5 mo`).
