# Signal Discipline (v1.9)

How the desk reads technical evidence honestly: count independent families, never repaint, prove that every
extra filter earns its place, treat breakouts without volume as unconfirmed, and show users why a name is or
is not on the list. Deterministic, free data, no model, no vendor scores or formulas.

## 0. Rules that override everything here
- Thresholds that change whether a recommendation is allowed are config rows, NULL until signed. While NULL
  the measure is computed, shown and stored as "advisory" and does not enforce.
- Computed on completed daily bars only (§2). Missing data is never zero.
- Advisory only. No order tool. No external AI. Community or web content is data, never a rule (G9, G11).

## 1. Count families, not indicators
Several indicators from one family usually say the same thing; counting them as separate confirmations is
double counting.
| Family | Question it answers | Members (examples) |
|---|---|---|
| TREND | Which way is the larger move going? | price vs 20/50/200-day averages, average slopes, trend stage, ADX |
| MOMENTUM | Is the move gaining or losing speed? | rate of change, RSI, MACD, stochastic, CCI |
| PARTICIPATION | Is volume supporting the move? | up/down volume ratio, volume vs 50-day average, on-balance volume |
| STRUCTURE | Where is price relative to swings and zones? | pivots, support/resistance zones, breakouts/breakdowns, relative strength vs benchmark |
Rules:
1. A **confirmation count** is the number of distinct families that agree with the proposed direction (0–4).
   Within a family the vote is the family's primary indicator (or the median of its members); extra members
   add nothing.
2. Votes are **never averaged across families** into one headline buy/sell label. Show the four family states
   side by side.
3. If any family opposes another, raise `DISAGREEMENT` naming the families ("trend up, momentum down").
   Conflicting signals are information, not noise to be averaged to neutral.
4. Each indicator answers its own question only. Momentum oscillators are read relative to the trend stage:
   oversold in a stage-4 downtrend is not bullish (G23); overbought in a stage-2 uptrend is not a sell.
5. The Strategy Builder warns when a new block duplicates a family already used ("RSI and stochastic both
   answer momentum"); it allows it but the duplicate adds no confirmation.
6. Entry requires the location framework's confirmation stages first; the family count is context for them,
   never a substitute.

## 2. Closed bars only; no repainting; replayable
1. Every score, signal, posture state and stored snapshot is computed from **completed** daily bars. The as-of
   is the last completed session close. During market hours the engine shows the prior close and labels
   "intraday not used".
2. Weekly and monthly values use only completed weeks and months (a week is complete at the last trading
   day's close).
3. A signal's value never changes after the bar it was computed on has closed. Corrections to source data
   create a new versioned snapshot; the old one is kept.
4. **Replay test:** recomputing any stored snapshot from bars up to its as-of date must reproduce it exactly.
   The CI suite replays a sample of stored snapshots and fails on any difference.
5. No look-ahead: any rule using future bars (pivot confirmation delay, next-bar execution in backtests) uses
   them only after they exist; backtests execute on the next bar (backtesting standard).

## 3. Filter ablation — every extra filter must earn its place
Applies to any entry filter, extra confirmation, regime condition or parameter added to a strategy or a
Rules Pack setup, whether by the user in the Builder or by the engine's own proposals.
1. Run the same setup **with and without** the addition, on the same data, same costs, same sample.
2. Admit it only if all hold (config keys NULL until signed):
   - out-of-sample expectancy (R) improves by at least `ABL_MIN_GAIN` versus the base setup;
   - the filtered sample still has at least `ABL_MIN_TRADES` trades;
   - the improvement holds in at least `ABL_MIN_PERIODS` of `ABL_SPLITS` non-overlapping time sub-periods, and in
     at least two market regimes where the data allows (a filter that wins on one timeframe or period and
     loses on another is rejected);
   - each filter variant tested counts as trials in the append-only trial counter (advisor discipline §4), so
     the deflated Sharpe and overfitting probability see the extra search.
3. Otherwise the result is `FILTER_REJECTED_NO_INCREMENTAL_VALUE`, shown with base versus filtered side by side.
4. The same test applies to adaptive-parameter proposals from the engine (engine-self-learning gates G-A–G-N);
   it is an additional gate, not a replacement.

## 4. Breakouts need volume
- `LOW_VOLUME_BREAKOUT` is raised when the breakout bar's volume is below `LVB_RATIO` × its 50-day average
  volume (config; NULL until signed; display-only fallback 1.0, labelled "advisory").
- Effect: the breakout does not count as a confirmation stage; the verdict is at most MONITOR; the ratio is shown.
- Optional context only: proximity to a round-number level (within a fraction of ATR, increments by price band in
  config) is shown as a confluence note with weight 0 by default; it can enter a strategy only through the
  ablation test in §3. It is never a gate.

## 5. Funnel transparency and preset funnels
1. The Discover list and the Intelligence panel show the **count remaining after each stage**: universe →
   eligible → fundamentals computed → passed quality gate → undervalued band → not a value trap → timing and
   location trigger present. Each count opens the symbols dropped at that stage with the top reason code.
2. Per run, store aggregate stage counts and per-symbol drop reasons for system-scope symbols only (no user link).
3. **Preset funnels** are user-owned saved parameter sets (view filters, universe narrowing, sort order) stored in
   that user's rows. A preset may only narrow. It can never disable a gate, lower a gate threshold, or bypass a
   veto; an attempt is rejected with the reason.

## 6. Untrusted content
Community posts, screenshots of other people's charts, headlines and web text can nominate a symbol for a rules
check. They never change a score, rule, threshold or verdict, and the engine never learns from them.

## 7. Golden evals
See `evals/golden-scenarios.md`, G52–G56 (added in v1.9).
