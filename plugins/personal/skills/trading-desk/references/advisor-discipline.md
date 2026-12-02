# Advisor Discipline (v1.8)

How the desk behaves as an advisor, not only as a calculator: when to stand aside, how honest its
evidence is, how it reads the market backdrop, and how it helps the user avoid their own habits.
Everything here is deterministic, runs on free data, calls no model, and never names or copies another
vendor's scores or formulas. Published academic methods are cited by their academic names.

## 0. Rules that override everything here
- Money-adjacent thresholds (anything that changes whether a recommendation is allowed) are config rows,
  NULL until the user signs them. While NULL: the measure is computed, shown and stored, marked
  "advisory", and the gate it would feed does not enforce. Proposed defaults appear in the ADR draft,
  never in code.
- Information features (habits card, after-close check, tax note) never block, never scold, never
  profile personality. They state counts and ratios from the user's own rows, and nothing leaves that user.
- Missing data is never zero. Insufficient sample prints "not enough trades yet (n of n_min)".
- Advisory only. No order tool. Execution stays manual. No external AI.

## 1. Plan first; "do nothing" is an answer
1. Every proposal states, before any reward talk: **when to buy** (trigger), **what to buy** (symbol and why
   it ranks), **when to sell** (invalidation, targets in R, time stop). Already in the plan template; the
   engine refuses to render a proposal missing any of the three.
2. **Cash is a position.** When the market posture (§2) is DEFENSIVE, or no setup passes the gates, or
   the data is degraded, the engine's daily output is `NO_ACTION_TODAY` with reason codes
   `NO_SETUP | DEFENSIVE_POSTURE | DATA_DEGRADED | GATES_NOT_SET | EARNINGS_WINDOW`. It maps to the
   existing four states as NO CHANGE (or MONITOR when a watchlist name is close). It never forces a pick.
3. Selection is the foundation: a weak setup is not rescued by management. Trade Quality Score gates
   (location framework) are applied before any management discussion.
4. News and filings are flags, not signals. Text from headlines or filings can nominate a symbol for a
   rules check; it never changes a verdict and no model reads it.

## 2. Market posture gauge (public data, system scope)
Purpose: a market-wide backdrop that decides when new buying is allowed. It is insurance, not alpha, and
it is always presented that way.

**Inputs (nightly, symbols and index data only; no user link, ADR-APP-027):**
| Input | Definition |
|---|---|
| Trend | SPY close vs its 200-day SMA, and the SMA's 20-day slope sign |
| Breadth (sample) | % of the nightly-pass symbols (top 300 by fundamentals) closing above their own 50-day SMA, labelled "sample breadth" |
| Volatility | 20-day realised volatility of SPY, percentile vs its own last 252 days; the VIX index close from the free chart endpoint is shown beside it when available |
| Context only (never a trigger) | Cyclically adjusted market P/E from the published Shiller series; 10-year minus 2-year Treasury spread from FRED |

**States:** `OFFENSIVE` (trend up AND breadth ≥ B_hi), `DEFENSIVE` (trend down OR breadth ≤ B_lo),
`NEUTRAL` otherwise. B_hi and B_lo are config, NULL until signed.

**Confirmation speed (a user setting, bounded by the frozen core):**
| Setting | Meaning | Default |
|---|---|---|
| CONFIRMED | state changes only after K_confirmed consecutive closes in the new state | **yes** |
| STANDARD | K_standard consecutive closes | |
| FAST | K_fast consecutive closes | |
Each K is config (NULL until signed; while NULL, a transient fallback of 5/3/1 closes is displayed as
"advisory"). Speed changes only how quickly the posture flips. It never relaxes any risk rule, gate,
eligibility check or evidence level. Aggressive users get earlier flips and more whipsaws; the panel says so.

**Effects (when thresholds are signed):**
- OFFENSIVE: normal engine behaviour.
- NEUTRAL: normal behaviour; new entries require Trade Quality ≥ the usual bar plus one extra
  confirmation stage (config).
- DEFENSIVE: no new entry may be ACTION RECOMMENDED (output `NO_ACTION_TODAY`, reason
  `DEFENSIVE_POSTURE`). Existing holdings get a **RISK REVIEW prompt** (never an automatic sell)
  listing de-gross candidates ordered by weakest Timing and Comfort, in line with "cheapest fix first".
  Trimming and hedging remain the user's decision.

**Honesty panel (always visible with the posture):**
1. "This is insurance. Its cost is lagging in strong bull markets and whipsaws near the average."
2. A computed **cost-of-insurance table** from SPY bars: the last 3 posture changes, the drawdown avoided
   or missed after each, and whipsaw count over 10 years.
3. Reference evidence held by the desk: on a 1999–2026 QQQ test, exiting below the 200-day average cut
   the worst drawdown from 83% to 59% (41% with a 250-day average) at a cost of roughly 1–4% a year in
   strong markets. Shown as the desk's own test, with its date.
4. "The posture does not call tops or bottoms."
Hysteresis: while a confirmation window is running, the panel shows "change pending, day x of K" and no
alert fires. Posture flip-flops inside the window never reach the user.

## 3. Selection inputs
- **Liquidity and movement** (universe filters, extending scorecard §6): minimum 50-day dollar volume
  (already in the funnel), plus minimum ATR(14) as a % of price `ATRP_min` (config, NULL until signed).
  A stock that does not move enough offers no swing; one that cannot be traded cleanly is excluded.
- **Sector strength** is added to Timing (scorecard-1.1): sector fund relative strength vs SPY (3m and 6m
  percentile), using the eleven standard sector funds mapped from the company's SIC code. Stocks with no
  sector mapping skip this input (weights renormalised, confidence reduced).
- **Earnings window**: unchanged (5 trading days).

## 4. Backtest honesty — more trials, more doubt
A strategy that wins after 200 tries is not as convincing as one that won on its first. The Lab therefore
tracks and discounts the search itself.
1. **Trial counter.** Every distinct parameter set evaluated for a strategy family on the same data is
   one trial, including sweep points and abandoned variants. Stored append-only per strategy
   (`strategy_trials`); deleting a variant never reduces the count. The Lab shows "Tried N variants" next
   to every result.
2. **Deflated Sharpe Ratio (Bailey and López de Prado).** For the selected variant with sample Sharpe
   `SR̂`, T observations, skewness `γ3`, kurtosis `γ4`, and `V` = variance of the Sharpe ratios across the
   N trials:
   `SR0 = √V · [ (1 − γE)·Φ⁻¹(1 − 1/N) + γE·Φ⁻¹(1 − 1/(N·e)) ]`, γE = 0.5772…
   `DSR = Φ( (SR̂ − SR0)·√(T − 1) / √(1 − γ3·SR̂ + ((γ4 − 1)/4)·SR̂²) )`
   DSR is a probability that the true Sharpe exceeds zero after discounting for the search. **Unit tests
   must reproduce the worked examples in the published paper before release**; the formula above is the
   implementer's starting point, not an authority.
3. **Probability of Backtest Overfitting (CSCV).** Build the matrix of per-period returns (T rows, N
   trials). Split T into S equal blocks (S config, default 16). For each of the C(S, S/2) ways to choose
   half the blocks as in-sample: pick the trial with the best in-sample Sharpe, find its rank among all
   trials out-of-sample, convert to a logit. **PBO = share of combinations where the logit ≤ 0.** Run
   server-side in chunks with a time budget; if N < N_min_pbo, show "too few trials to estimate".
4. **Gates (NULL until signed, in the evidence-ladder ADR family):** promotion above L1 requires
   `DSR ≥ DSR_min` and `PBO ≤ PBO_max`. While NULL both are shown as advisory and promotion above L1
   stays blocked as today.
5. Plain hold-out testing alone is never presented as proof. The Lab labels every result "hypothetical".

## 5. Your habits (information only, per user)
Computed from that user's own closed and open trades; stored in that user's RLS rows; never pooled.
| Measure | Definition | Shown when |
|---|---|---|
| Trading pace | entries per month and annualised turnover vs the plan's own expected frequency | n ≥ n_min |
| Plan adherence | share of trades whose entry, stop, size and exit matched the written plan (`setupReview`) | n ≥ n_min |
| Unplanned entries | entries with no matching engine setup | any |
| Hold-time asymmetry | median holding days of losers ÷ median of winners | ≥ n_min winners and losers; flag `LOSERS_HELD_LONGER` at ratio ≥ R_hold (config) |
| Cost drag | estimated cost per round trip (config assumption) × trades | always, labelled estimate |
The card states facts and what the plan would have said. It never moralises, never suggests larger size,
never infers a personality, and never blocks a trade. Findings with n below n_min read "not enough trades
yet". Research behind it: heavy trading and holding losers longer than winners both reduce results.

## 6. Limits block — required on every proposal and on every Intelligence panel
Fields (all required; the renderer fails the build if any is missing):
`evidence_basis` (backtest | forward | none), `sample_size`, `ladder_level`, `hypothetical_label` (true when
evidence_basis = backtest), `as_of`, `readiness`, `would_change_the_call` (the strongest failing check plus
the invalidation level), `cost_if_wrong` (the loss in R at the stop; "size not computed" per OD-005),
`advisory_statement`, `conflicts_statement`.
- `advisory_statement` (config text): analysis and scenarios, not a licensed adviser, no guarantee, the user
  decides and executes.
- `conflicts_statement` (config text, wording needs the user's sign-off and legal review): the desk places no
  orders and takes no payment tied to any trade or product.
Plain language, one screen, no hedging boilerplate repeated per paragraph.

## 7. Tax and account placement note (information only)
For high-turnover strategies, show once per strategy: short-term gains are taxed as ordinary income, rules
that trade often are generally better held in a tax-advantaged account where the user's account type allows
it, and shorting is not available in retirement accounts. Account types come from the user's own data. No
tax figures; the rules-tax-accounts reference holds the details.

## 8. After-close check (daily, deterministic)
One card after the close: holdings within `NEAR_INVALIDATION_ATR` of their invalidation (config), rejection
codes issued today, drift alerts, posture changes pending or confirmed, earnings inside 5 trading days,
replacement candidates, and anything stale. Each line links to its evidence. Empty sections read "none".

## 9. Optional watch-flags from public filings (default OFF)
Behind `engine.insider_flags_enabled`: from SEC EDGAR Form 4, an `INSIDER_BUYING_CLUSTER` flag when at least
`INS_MIN_BUYERS` distinct insiders made open-market purchases within `INS_WINDOW_DAYS`; shown with
transaction dates and the note that filings arrive up to two business days after a trade. Institutional
holdings filings (13F) arrive up to 45 days after quarter end and are shown only as "last reported" context.
These flags never enter a score, a gate or a verdict.

## 10. Golden evals
See `evals/golden-scenarios.md`, G39–G51 (added in v1.8).
