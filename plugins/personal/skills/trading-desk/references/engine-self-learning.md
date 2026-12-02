# Engine Self-Learning — how the in-app engine improves on its own, and the gates that stop drift (v1.6)

The platform calls no external model. "Learning on its own" therefore means **bounded statistical
learning**: the engine measures outcomes, searches a small, pre-declared parameter space, and
proposes changes a human approves. It never rewrites rules, never invents new indicators, never
touches the frozen core. This file is the contract for that loop. Companion:
`learning-and-drift-control.md` (evidence ladder, lessons, drift monitors).

## 1. What the engine may learn (adaptive layer only)
1. **Parameter tuning** inside the bounds table in `location-framework.md` §9 and the setup
   library's declared ranges (ATR multiples, pullback depth, volume multiples, TQS bands, RS lookbacks).
2. **Setup weighting** — which setups in the library earn promotion per the evidence ladder, which
   are demoted or retired.
3. **Regime conditioning** — per-setup expectancy by regime bucket (risk-on / mixed / risk-off), so a
   setup can be marked "risk-on only".
4. **Lessons** — process observations (max 15 active, 90-day review), never rule changes.
5. **Universe hints** — symbols/sectors where a setup's expectancy is persistently negative get a
   "deprioritise" flag (never a ban without the user).

## 2. What it may never learn (frozen core — ADR required)
Risk per trade and heat caps · drawdown brakes · the four states and the L3 gate · eligibility by
account type · the rejection codes (CHASE, LATE_SHORT, TREND_CONFLICT, ADD_WITHOUT_SETUP,
COVER_WITHOUT_INVALIDATION, ENTRY_DRIFT) · the decision order (structure → flow → catalyst → R/R →
action) · no sizing in-app until OD-005 · advisory-only · the backtest minimum standard · the
evidence-ladder thresholds (ADR-APP-033) · the no-external-AI rule.

## 3. The learning cycle (deterministic; runs weekly, proposals only)
1. **Measure** — per strategy and per setup: n, win rate, avg W/L, expectancy, PF, bootstrap 90% CI,
   top-trade share, plan-followed, regime split (from `learning_stats.py` logic).
2. **Search** — for strategies at ≥ L2 only: a coarse grid or coordinate search over ≤ 3 parameters
   at a time, inside bounds, **walk-forward**: tune on the first ⅔ of the window, confirm on the
   last ⅓ and on SPY-benchmarked out-of-sample bars. A candidate must beat the current parameters
   out-of-sample by expectancy ≥ +0.05 R AND not worsen max drawdown by > 10% AND keep PF ≥ 1.3.
3. **Propose** — one `desk_proposals` row per change: current vs candidate, in/out-of-sample
   metrics, trades, regimes, the bound it stays inside, review_by date. Also promotion/demotion/
   retire/pause proposals from the ladder, and lessons.
4. **Human gate** — the user approves or rejects. Approval records who/when/which version.
5. **Version** — an approved parameter change bumps the adaptive layer version (e.g. rules-pack
   1.6.1); the frozen core hash is unchanged or CI fails.
6. **Watch** — after any change, drift monitors compare the next 20 trades to the pre-change
   baseline; a breach auto-proposes a rollback (never auto-applies it).

## 4. Hard gates against drift
| Gate | Rule |
|---|---|
| G-A Sample floor | No parameter proposal below 30 closed trades for that strategy; no promotion below the ladder thresholds; below 10 trades nothing is computed |
| G-B Bounds | Every tunable has a declared min/max; a proposal outside bounds is invalid and logged |
| G-C Step size | One version may move a parameter by at most 25% of its bound range |
| G-D Rate limit | At most 2 approved parameter changes per strategy per quarter; at most 1 per month |
| G-E Out-of-sample | No proposal without a walk-forward or holdout confirmation; in-sample-only results are shown but cannot be proposed |
| G-F Benchmark | A strategy that underperforms its declared benchmark and SPY risk-adjusted over 12 months is flagged `UNDERPERFORMS_BENCHMARK` and cannot be promoted, whatever its parameters |
| G-G Frozen hash | The frozen core (rules + rejection codes + thresholds keys) is sha256-pinned; CI blocks any PR changing it without an ADR reference |
| G-H Golden evals | G1–G22 must pass on every Rules Pack version; a failure blocks release |
| G-I Human approval | Nothing in §1 applies without an approved proposal; expired proposals (review_by passed) are dropped |
| G-J Rollback | Post-change drift breach → rollback proposal; two breaches → the strategy is paused pending review |
| G-K Regime guard | A parameter tuned in one regime bucket is proposed as regime-conditioned, not global, unless ≥ 2 regimes are in-sample |
| G-L No new signals | The engine may re-weight listed indicators but may not introduce an indicator or rule not in the Rules Pack; new ones arrive by a skill version from the Research Desk |
| G-M Data hygiene | Bars from the live source only; a proposal built on a window with gaps or stale bars is invalid |
| G-N Independence | Learning is per user (D3/D4); no pooled statistics; proposals cite only that user's trades and public bars |

## 5. The Research Desk's role in the loop
Monthly (or on request) the user brings aggregate scorecards (no account data) here. The Desk
reviews proposals the engine made, checks them against the evidence base, drafts ADRs for anything
touching the frozen core, and ships new knowledge as a skill version → new Rules Pack via PR → golden
evals → version stamp. The engine learns parameters; the Desk learns methods.

## 6. Why not an in-app language model that "learns"
It would reintroduce external AI (ruled out), and a model's "learning" from a few hundred trades is
narrative, not evidence. The statistical loop above learns only what the data can support, and
every change leaves a signed trail. If natural-language instruction is wanted later, a self-hosted
model may *translate* text into the Strategy DSL (D7) — translation only, never decision-making.
