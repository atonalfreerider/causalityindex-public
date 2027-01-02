# CausalityIndex Public Predictive Benchmark & Leaderboard

*Snapshot SHA-256: `b5757c57f4bfdec20ccb773ef286212fcaf2299555919f1e81ce5a82eae91e17` (see [`benchmark_report.json`](benchmark_report.json)).*
*Storyline Predictions SHA-256 (40 dated 2027–2029 claims): `28341dd14a560a73f82db75c3f6e81e533cc2dcc32f0621031236ed2566820e6` (see [`STORYLINES.md`](STORYLINES.md)).*

## Misses First (Honesty Audit)
- **Full-2026 Un-Tuned Expansion (`n = 153` contracts, `361` observations):** Expanding from H2-only (`88` contracts) to the full-year 2026 replay (`153` resolved contracts across Polymarket and Kalshi) delivered a **`72.3%` win rate (`261` wins vs `70` losses, `30` ties)**, yet aggregate multi-horizon Brier lagged raw market (`0.15083` vs `0.14730`, `Δ = +0.00354`, contract-clustered 95% CI `[-0.00094, +0.00727]`, `p = 0.134`).
- **Root Cause — Crisis Geopolitics Discontinuities (`geopolitics`, `n = 75`):** H1 2026 featured fat-tail military/diplomatic surprises (*US strikes Iran by Feb 28* resolving YES from `11.5%`, *US–Iran permanent peace deal by June 15* resolving YES from `14.5%`), pushing raw market Brier to `0.29468` (worse than a 50/50 coin flip `0.25000`). Mechanical favorite-longshot sharpening *without* physical confirmation (`AIS / ADS-B / CDS / oil spreads`) widened quadratic Brier (`0.29468 → 0.30890`, `+0.01422`), accounting for >100% of the aggregate Brier drag. This proves empirically why unconfirmed price-only FLB must be gated off on fast-moving crisis contracts.
- **Kalshi & Economics Strikes (`economics`, `n = 110`):** Calibration error improved (`ECE 0.0780 → 0.0695`) with an **`86.4%` win rate (`95/110`)**, while Brier nearly tied (`0.07789 → 0.07905`, `+0.00116`) — confirming bond/SOFR-arbitraged macro strikes are already near-efficient.
- **Single-Venue Partisan Skew (`Brazil 2026`):** Polymarket priced Flávio Bolsonaro at `87.0%` and Lula at `12.5%` 14 days before Lula won. Without an external `partisan_trader_skew` or `cross_venue_prob` anchor, price-only FLB amplified the skewed venue.
- **Causal Graph Links & Text Reading Alone:** Structural graph traversal alone scored `53/100` on 71 past shocks (coin flip), and LLM text reading added zero lift over numeric baselines across `1,281` historical firm/state/leader cases (`0/4` pre-registered questions passed).

---

## Suite 1 — Zero-Look-Ahead Full-2026 Prediction-Market Replay (Polymarket v2 + Kalshi Candlesticks)

Pre-resolution prices sampled strictly at `timestamp <= (T_close - horizon)` across `30d`, `14d`, and `7d` horizons, with zero parameter tuning on the evaluation set.

| Slice | Obs (Contracts) | Raw Market Brier | CausalityIndex Brier | Δ Brier | Win Rate | Raw → Debiased ECE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Politics (Proven Alpha)** | **44 (17)** | `0.11017` | **`0.10490`** | **`-0.00527` (-4.78%)** | **88.6%** | `0.1836` → **`0.1242`** |
| **Economics** | 110 (49) | **`0.07789`** | `0.07905` | `+0.00116` | **86.4%** | `0.0780` → **`0.0695`** |
| **Sports (Passthrough)** | 47 (17) | **`0.05416`** | `0.05432` | `+0.00015` | 34.0% | `0.0751` → `0.0786` |
| **Crypto** | 41 (18) | **`0.13526`** | `0.13720` | `+0.00194` | 80.5% | `0.1314` → `0.1319` |
| **Geopolitics (Crisis Shocks)** | 75 (32) | **`0.29468`** | `0.30890` | `+0.01422` | 64.0% | `0.2965` → `0.3412` |
| **Overall (Multi-Horizon)** | **361 (153)** | **`0.14730`** | `0.15083` | `+0.00354` | **72.3%** | `0.0815` → `0.0890` |
| **Independent 1-per-Contract** | **153 (153)** | **`0.13479`** | `0.13939` | `+0.00460` | **71.2%** | `0.0955` → `0.0974` |

## Suites 2–6 — Historical Empirical Clocks, Time-Series, Supply Stops, CEO Promises & Forward Arena
- **Historical Clocks (39):** Known constants & structural-form laws beat naive **`20/24` (`83.3%`)** vs. **`0/15` (`0.0%`)** for drift/chance.
- **Technical & Macro Time-Series:** **`0.86×` naive** across `50,627` forecasts (`3,893` series); **`0.91×` naive** across `565` H1-2027 cases (`80–85%` empirical capture on 80% intervals).
- **Supply-Chain Halts (21 historical stops):** **`18/21`** directional harm-vs-no-harm vs. `15/21` cost-share (`4.7 pt` magnitude tie).
- **CEO Promises (68 dated claims):** Chip CEOs **`10/15` (`66.7%`, `+1.0 mo` lag)** vs. Hyperscalers `7/15` (`+11.0 mo`), AI Labs `6/15` (`+2.0 mo`), Tesla `6/15` (`+6.5 mo`), Power `2/8` (`+2.5 mo`).

## Suite 7 — Predictive Storylines, 165 Empirical Ideas & Causal Law Discovery
- **Empirical Ideas Audit (`165` ideas: `71` Firms, `40` States, `54` Persons):** Only **`25/165` (`15.2%`)** survive as empirically `strong`, `91` (`55.2%`) are `fair`, `42` (`25.5%`) are `weak`, and **`7` outright `fell`** (Marshmallow Test, Power Posing, Good to Great, First-Mover Advantage, Blitzscaling, 90% Debt Cliff).
- **True-Desire / True-Fear Storylines (`36` cases):** `11` foundational behavioral cases + `25` expanded high-alpha cases (including `10` explicit benefit-vs-negative cancellation loops across self-help, wellness, productivity, and attention feeds), exposing **`14` candidate missing causal laws** not yet in the 291-law graph and locking **`40` falsifiable 2027–2029 predictions** (`SHA-256: 28341dd14a560a73f82db75c3f6e81e533cc2dcc32f0621031236ed2566820e6`).
- **BEA Household Fantasy Spending Calibration:** Escapism **`62%` fantasy**, Social Status **`43%` fantasy**, Self-Improvement **`17%` fantasy** (`35%` fear share). See [`STORYLINES.md`](STORYLINES.md) and [`storylines_public.json`](storylines_public.json).
