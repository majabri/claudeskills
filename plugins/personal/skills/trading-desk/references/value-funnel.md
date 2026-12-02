# Value Funnel & Scorecard Amendments (v1.8, method scorecard-1.1)

Amends `stock-intelligence-scorecard.md` (scorecard-1.0). A cheap price is not a value idea until the
business passes a quality test, and a quality business is not a buy until the location framework agrees.
Uses only published academic measures and our own definitions, computed from free data (SEC EDGAR, FRED,
Nasdaq list, bars fetched per run). No vendor score, weight or name is used.

## 0. Rules that override everything here
- Thresholds that gate recommendations are config rows, NULL until signed (extends D18). While NULL the
  measure is computed, stored and shown as "advisory".
- Missing data is never zero; < 70% of a score's inputs → `n/a` (unchanged).
- Entities where a measure does not apply get `n/a` with the reason, not a forced number (§7).
- All coefficients and cutoffs below are the implementer's starting point. **Unit tests must reproduce
  textbook or published worked examples for every academic model before release.**

## 1. The funnel, in order
1. **Eligible universe** (scorecard §6) after exclusions (§7).
2. **Quality gate (Stage A):** `QLT ≥ Q_gate` AND `SAF ≥ S_gate` AND no hard veto (§4: Beneish, distress
   zone with Piotroski ≤ 3). Config, NULL until signed; while NULL Stage A is shown as "gate not set".
3. **Valuation (Stage B):** price vs the fair-value range → six-band label (§3).
4. **Trap check (Stage C):** value-trap detector (§4). A trap blocks NEW-idea status.
5. **Timing and location:** unchanged (location framework decides entry).
Order matters: a stock that fails Stage A is never listed as a value idea, however cheap.

## 2. New and amended inputs (published measures)
| Measure | Definition | Feeds |
|---|---|---|
| **Piotroski F (0–9)** | One point each: ROA > 0; operating cash flow > 0; ΔROA > 0; cash flow > net income; long-term debt / average assets lower than last year; current ratio higher; no new shares issued; gross margin higher; asset turnover higher | QLT (F/9 scaled to 0–100) |
| **Altman distress score** | Original 5-factor model for manufacturers (zones: < 1.81 distress, 1.81–2.99 grey, > 2.99 safe); the 4-factor non-manufacturer variant (zones: < 1.1 distress, 1.1–2.6 grey, > 2.6 safe) for other SIC groups. n/a for financial entities | SAF (zone mapped: safe 100, grey 50, distress 0), also a trap trigger |
| **Interest coverage** | EBIT / interest expense. A reference mark at 5 is drawn on the chart (Graham's classic minimum); it is not a gate | SAF (already) |
| **Beneish M (8-variable)** | Earnings-manipulation likelihood from two years of statements: receivables index, gross margin index, asset quality index, sales growth index, depreciation index, SG&A index, accruals to assets, leverage index. Flag when M exceeds `M_flag` (config; commonly cited −1.78, to be verified in tests). n/a for financial entities | Veto flag (not a score input) |
| **Earnings yield (EBIT / enterprise value)** and **return on capital (EBIT / (net fixed assets + net working capital))** | Published ranking idea. Computed for all eligible non-financial, non-utility symbols; each ranked as a universe percentile; their average is the **EY+ROC percentile** | Cross-check on value (§3) |
| **Margin trend** | Slope of the 5-year operating margin series, scaled by its level | QLT |
| **Years profitable** | Number of the last 10 fiscal years with positive operating income | QLT |
| **Predictability (ours)** | `100 × (1 − min(1, CV))`, CV = coefficient of variation of year-over-year growth of revenue and of EPS over up to 10 years (average of the two; needs ≥ 6 years) | QLT |
**QLT (scorecard-1.1)** = equal-weight mean of: ROE, ROIC proxy, operating margin, margin stability, FCF
conversion, Piotroski F/9, margin trend, years profitable, predictability (renormalised over available inputs,
coverage rule unchanged).
**SAF (scorecard-1.1)** = scorecard-1.0 inputs plus the Altman zone input.
**TIM (scorecard-1.1)** = trend stage 35, stock RS vs SPY 25, sector RS vs SPY 15, 63-day ROC 15, volume
trend 10 (when no sector mapping: sector RS dropped, weights renormalised). Composite weights unchanged.
Methodology version moves to `scorecard-1.1`; the golden evals must pass before it ships and old
snapshots keep their original version stamp.

## 3. Valuation bands and the third value cross-check
Let `r = price / fair-value midpoint` (fair value from M1–M3 as before; range and dispersion unchanged).
| Band | Rule (edges are config, NULL until signed; proposed defaults in the ADR draft) |
|---|---|
| Significantly undervalued | r ≤ E1 |
| Modestly undervalued | E1 < r ≤ E2 |
| Fairly valued | E2 < r ≤ E3 (proposed width: about ±10% around 1.0) |
| Modestly overvalued | E3 < r ≤ E4 |
| Significantly overvalued | r > E4 |
| Possible value trap | any undervalued band AND Stage C trigger (§4) |
No band when fair value is UNAVAILABLE ("valuation not supported by current earnings").
**EY+ROC cross-check:** if the EY+ROC percentile is ≥ 70 and the band is overvalued, or ≤ 30 and the band is
undervalued, flag `VALUE_METHODS_DISAGREE`, reduce confidence by 10 points and show both views. It never
overrides the fair-value range.

## 4. Value-trap detector and vetoes
`POSSIBLE_VALUE_TRAP` is raised when VAL ≥ `TRAP_VAL_MIN` (config) AND at least one trigger holds:
1. Altman distress zone.
2. Piotroski F ≤ `F_LOW` (proposed 3).
3. Beneish M above `M_flag`.
4. Revenue 3-year CAGR < 0 AND operating margin fell in at least 3 of the last 5 years.
5. Trend stage 4 AND trailing FCF negative.
Output lists the triggers that fired. Effects: not eligible as NEW idea; never BUY; held names get a
RISK REVIEW prompt. **Hard veto** (stricter): Beneish flag, or distress zone together with F ≤ `F_LOW`, removes
the symbol from the Discover list entirely until cleared (still visible on its own page with the reason).

## 5. Disagreement flag (every score)
For any score with ≥ 3 components, if the spread between the highest and lowest component percentile is
≥ `SPREAD_FLAG` (proposed 60), raise `DISAGREEMENT` and list the extreme components ("Quality 78: margin
stability 95th, latest operating margin negative"). The Composite is always shown beside its components.
A high-quality label with a negative latest operating margin, or Safety high with a distress zone, are the
canonical cases.

## 6. Industry-relative view
Alongside every absolute score show the **percentile within the company's industry group** (SIC 2-digit),
when the group has ≥ 15 eligible symbols; otherwise "peer group too small". Low-margin industries are judged
against peers and against the company's own 5-year history, not against the whole market only.

## 7. Where measures do not apply (`n/a`, with the reason)
| Entity | Treatment |
|---|---|
| Financial entities (SIC 60–67: banks, insurers, asset managers, real estate finance) | Fair value `n/a`; Altman, Beneish, EY+ROC `n/a`; scored on the inputs that do apply with a "financial entity" caution; excluded from the value-idea funnel |
| Regulated utilities (SIC 49) | Scored; EY+ROC excluded; caution "regulated returns" |
| Early-stage or turnaround (fewer than 8 reported quarters, or negative operating income in 3 of the last 3 years) | Scores computed with confidence capped at 50 and caution "early stage / turnaround" |
| Cyclical (existing definition) | Type label shown; margin trend read against the cycle (5-year window flagged) |
| Revenue mostly investment gains | Fair value `n/a` |

## 8. Staleness
Expected next filing date = last period end + deadline (10-Q 45 days, 10-K 90 days, config) + grace
(`STALE_GRACE_DAYS`). Past that date the fundamentals group is `STALE`: readiness DEGRADED, confidence factor
0.6, and the Intelligence panel says "latest filing is older than usual".

## 9. Display (Intelligence panel and Discover list)
Order on the panel: Stage A result → valuation band with the range and the methods used → trap and veto
flags → disagreement flags → industry percentile → timing and location. Each item is explainable (click).
Footer line, always: "Scores nominate ideas for review. The location framework and risk rules decide
timing. This is analysis, not advice." The Discover list sorts by Opportunity among symbols that passed
Stage A and are not trapped.

## 10. Learning from the new measures (inside the gates of `engine-self-learning.md`)
Each stored scorecard snapshot also keeps the band, Piotroski F, distress zone, Beneish flag, trap triggers and
EY+ROC percentile. Monthly outcome review adds expectancy by band, by F bucket, and by trap flag (does
`POSSIBLE_VALUE_TRAP` actually underperform?). Any reweighting follows G-A, G-E and the human gate; nothing
changes automatically.

## 11. Golden evals
See `evals/golden-scenarios.md`, G33–G38 and G51 (added in v1.8).
