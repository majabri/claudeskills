# Account Strategy Parameters (v1.11)

Each account trades under one active strategy. The strategy decides how that account trades: which sides,
how much to risk per trade (and so how many shares), the reward:risk floor, and which universe to scan. The
platform's rules always bound it: a strategy may only tighten a platform limit, never loosen one.

## 0. Rules that override everything here
- Frozen core, the location framework (buy the lower swing, short the upper swing, never chase), the IPS limits
  read from `ips_lite`, account eligibility, the market posture and the evidence ladder always apply.
- A value the user types into their own account strategy is that user's configuration, held in that user's rows.
  It is not a platform default and never crosses users.
- Missing is never zero. A parameter that is not set is "not set", and anything that depends on it says so.
- Advisory only. The strategy never places an order.

## 1. Parameters (per account strategy)
| Parameter | Meaning | Rule |
|---|---|---|
| `sides_allowed` | LONG or LONG+SHORT | SHORT needs an eligible account (not IRA/custodial) and `engine.shorts_enabled` (ADR-APP-034) |
| `risk_per_trade_pct` | % of account equity at risk from entry to invalidation | User-set. NULL = not set. Effective value = min(user value, ladder cap) (§2) |
| `min_reward_risk` | Smallest reward:risk a new entry must offer | Optional. Cannot be set below the framework's pass line of 1.5. NULL = framework default (2:1 preferred, below 1.5 passes) |
| `entry_style` | How entries are found | Fixed: lower-swing longs / upper-swing shorts. Breakout entries are not offered in-app (Desk-only, D12) |
| `max_open_positions` | Position count cap | Optional; cannot exceed the IPS limit |
| `max_position_pct` | Largest single position | Optional; cannot exceed the IPS concentration cap |
| `universe` | Holdings, watchlist, discovery on/off | Discovery still passes the value funnel and eligibility |
| `margin_allowed` | Use margin | Only if the IPS margin rate is set; never beyond the IPS margin cap |

## 2. Share count
`shares = floor( account_equity × effective_risk_pct ÷ (entry − invalidation) )`
- `effective_risk_pct = min(risk_per_trade_pct, ladder_cap)`. The ladder cap comes from the risk policy ladder
  (`references/risk-sizing.md` §1a) by the strategy's evidence level. Until the risk ADR (R1–R7) is signed, the
  cap is the skill's documented default of 0.5% (decision D30). A higher user value is accepted but capped, and
  the plan says "your strategy asks for x%; the ladder allows y% until the edge is proven".
- Rounded down; then limited by `max_position_pct`, the IPS concentration cap and buying power. Show the formula,
  every input, and the as-of.
- "Not computed" with a reason code when an input is missing: `NO_ACCOUNT_STRATEGY_RISK`, `NO_EQUITY`,
  `NO_INVALIDATION`. Entry, invalidation and R targets are always produced.
- Feature flag `engine.sizing_from_strategy_enabled`, default off, enabled only by the owner after the ADR for
  this change is signed.

## 3. Reward:risk floor
If `min_reward_risk` is set and a setup offers less, it is not recommended: code `RR_BELOW_STRATEGY_MIN`, state
MONITOR, the offered and required ratios shown. Values below 1.5 are rejected when saved.

## 4. Verbs on screen (industry standard)
The user-facing action words are BUY, SHORT SELL, SELL, COVER and WAIT. Internal action codes stay unchanged.
| Screen word | Internal |
|---|---|
| BUY | buy, and add (shown as "BUY — add to position") |
| SELL | sell, and trim (shown as "SELL — part" or "SELL — all") |
| WAIT | MONITOR and NO CHANGE, with the reason |
| SHORT SELL, COVER | only when shorts are enabled and the account is eligible; otherwise hidden |
RISK REVIEW is a state label shown beside a verb, not a verb.

## 5. Strategy tab principles
- One place per account for these parameters. No duplicate settings elsewhere.
- Locked rules (location framework, entry style, frozen pass line, IPS limits, eligibility) are shown read-only
  with the reason they are locked.
- Plain wording. Each setting says what it does and what the platform limits it to.
- Remove controls, labels and code that no longer apply.

## 6. Golden evals
See `evals/golden-scenarios.md`, G65–G70 (added in v1.11; G24 amended).
