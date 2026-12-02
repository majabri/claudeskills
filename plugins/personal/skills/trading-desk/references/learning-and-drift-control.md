# Learning Over Time & Drift Control

Goal: get better at producing **winning strategies** without drifting from the rules that
keep the account alive. The skill never rewrites itself silently. It learns through a
governed loop: evidence → proposal → the user's approval → a new versioned rule or lesson.

## 1. What "winning" and "maximizing profit" mean here
Maximize **long-run growth of equity after costs and taxes, within the risk constraints**.
It does not mean maximizing any single trade, or raw return at any risk.
- Primary metric: **expectancy per trade (R)** × number of good opportunities taken.
- Health metrics: profit factor (gross wins ÷ gross losses), avg win/avg loss, max drawdown,
  CAGR ÷ max drawdown (MAR), plan-followed %.
- **The benchmark test:** the strategy is "winning" only if it beats buy-and-hold of the
  relevant index (QQQ/SPY) on a risk-adjusted basis (MAR or return per unit of drawdown)
  over the same period, after costs and taxes. If it doesn't, simpler is better.
- Never optimize for win rate alone. Trend systems can win 30–40% and be excellent;
  high-win-rate systems can hide blow-up tails.

Profit levers, in order of safety:
1. Stop trading setups with proven negative expectancy.
2. Allocate more opportunities (not more risk per trade) to proven setups.
3. Improve exits (avg win/avg loss) and cut plan violations.
4. Trade less in hostile regimes.
5. Reduce costs, slippage and short-term taxes.
6. Let compounding work.
7. Only then, move up the risk ladder when phase criteria are met.

Never: raise risk above the ladder, add margin to catch up, average down, or martingale.

## 2. Frozen core vs adaptive layer
**Frozen core (changes only by an ADR signed by the platform owner):**
- The non-negotiable boundaries in SKILL.md.
- Advisory-only; no order tool.
- The risk ladder caps, heat caps and drawdown brakes (risk-sizing §1a).
- IPS gates.
- The evidence contract and the four states.
- Sizing from the stop.
- Account eligibility.
- Tax and rule checks.
- The backtesting standards.
- This file's promotion thresholds.

**Adaptive layer (can change through the evidence ladder below):**
- Which setups are active.
- Setup-specific filters (regime required, min confluence score, MA length).
- Management tweaks (partial-profit point, trailing method) *within* the frozen rules.
- The lesson library.
- Watchlist and universe.

If a proposed change touches the frozen core, it is an ADR proposal, never a lesson.

## 3. Evidence ladder (how an idea becomes a rule)
| Level | Name | Requirement to reach it | Allowed use |
|---|---|---|---|
| L0 | Idea | Written hypothesis + why it should work + what would disprove it | Discussion only |
| L1 | Backtested | Passes `backtesting.md` §1 standards (costs, benchmark, out-of-sample, second asset, sweep) | Paper trades only |
| L2 | Paper / pilot | ≥20 paper or ¼-size trades, plan-followed ≥80%, live expectancy > 0 | Pilot size (¼ of normal risk) |
| L3 | Validated | ≥30 live trades; **bootstrap 90% lower bound of expectancy > 0**; profit factor ≥1.3; no single trade >40% of total profit | Normal risk per the ladder |
| L4 | Core playbook | ≥60 live trades across ≥2 regimes, still L3-valid on a rolling basis | Normal risk; eligible for the phase-B ladder |

**Demotion** (proposed automatically, applied only on approval):
- Rolling 30-trade expectancy below 0 → drop one level.
- Rolling expectancy below the lower control limit (§5) → pause the setup (pilot size only)
  pending review.
- ≥30 trades with expectancy ≤0 → "retire setup?" proposal.

**Multiple-testing rule:** the more setups and variants tested, the more will look good by
luck. Count variants tried per setup family. If more than 5, require the L3 lower bound on
out-of-sample trades only.

## 4. Lesson library governance
A lesson is a short, testable statement tied to evidence. Example: "Base breakouts taken
while RSP/SPY is falling have expectancy −0.2R (n=24); require breadth confirmation."

Lesson schema: id, statement, scope (setup_tag / regime / account type), evidence (trade
ids, n, stats), created, review_by (≤90 days), status (proposed / approved / expired /
retired), supersedes, conflicts_with.

Rules:
- **One trade is an anecdote.** A lesson needs n ≥10 relevant trades, or a clear rule
  violation (a process lesson, e.g. "moved stop down").
- Max **15 active lessons** per knowledge-pack version. To add one beyond that, retire or
  merge one. Prevents prompt bloat and contradiction.
- **Contradiction check:** a new lesson that conflicts with an active one must name it and
  propose which one wins, with evidence.
- **Expiry:** every lesson is re-validated at its review date against new trades. If it isn't
  re-validated, it expires. Markets change; stale lessons are a drift source.
- Lessons can refine the adaptive layer only. A lesson can never loosen the frozen core.
- Process lessons (discipline, execution) are separate from market lessons. Both are tracked.

## 5. Drift monitoring
**A. Performance drift (is the edge decaying?)**
- Rolling 20- and 30-trade expectancy per setup and overall, versus the setup's L3 baseline.
- Control limits: baseline expectancy ± 2 × (std of R ÷ √window). A breach of the lower limit
  becomes a drift alert, which becomes a proposal (halve pilot size, pause, or review).
- Regime attribution first: many "drifts" are regime changes. Compare against the setup's
  own performance in the same regime before concluding the edge is gone.

**B. Style drift (is behavior moving away from policy?)**
Track against policy and flag when any of these moves more than a set band from its
90-day norm:
- avg risk % per trade;
- avg holding period;
- share of counter-trend trades;
- share of trades held through earnings;
- sector/cluster concentration;
- margin usage;
- trades per week (overtrading);
- plan-followed %.

**C. Agent / recommendation drift (is the AI's behavior changing?)**
- **Golden eval set** (`evals/golden-scenarios.md`): fixed scenarios with required verdicts.
  Run it on every knowledge-pack version and model change, and monthly. Any failure blocks
  the release or flags the model change.
- **Contract compliance rate:** % of plans with all required fields; it should stay at 100%.
- **Recommendation mix:** the ratio of ACTION / MONITOR / NO CHANGE / RISK REVIEW, and avg
  proposed R:R. A sudden shift without a regime change is a drift flag.
- Record `knowledge_pack_version` and model on every recommendation, so any change in
  behavior can be traced to its cause.

**D. Knowledge-pack drift (is the skill bloating or contradicting itself?)**
- Every change goes through a new version + CHANGELOG entry citing evidence.
- SKILL.md stays under ~500 lines; details go in references.
- A quarterly prune removes outdated, duplicated or unused guidance.
- Frozen-core sections carry a "FROZEN, ADR required" marker. A diff touching them without
  an ADR ref is rejected.

## 6. Review cadence
| Cadence | What | Output |
|---|---|---|
| Every closed trade | R-multiple, plan-followed, mistake tag, regime tag | Graded record; ≤1 lesson proposal |
| Weekly | Open risk, heat, rolling stats, style-drift bands | Drift alerts (if any) |
| Monthly | Performance attribution (setup / regime / sizing / timing / execution), benchmark comparison, golden evals | Setup promote/demote proposals |
| Quarterly | Evidence ladder review, lesson expiry, knowledge-pack prune, policy-ladder phase check | New skill version (if warranted) + ADR proposals |

## 7. How to answer "what's the winning strategy now?"
1. Start from the current setup registry (levels L2–L4, their stats, regime fit).
2. Filter by today's regime and each account's eligibility.
3. Rank by *expected contribution*: expectancy × opportunity count, penalized by sample
   uncertainty and correlation to current holdings.
4. Propose the plan with the evidence level of each setup stated ("L3, n=41, expectancy
   +0.32R, 90% CI +0.05 to +0.58").
5. Say plainly when the honest answer is "the benchmark": if no setup beats buy-and-hold
   risk-adjusted, recommend the simpler core and a trend-layer hedge.
