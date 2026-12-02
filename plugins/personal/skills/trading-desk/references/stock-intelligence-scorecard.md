# Stock Intelligence Scorecard & Discovery (v1.7, amended by value-funnel.md in v1.8 → method scorecard-1.1)

Platform-native measures for value, growth, quality, safety, timing, resilience, overall and opportunity,
plus fair-value range, confidence and data readiness. **Never** use, reproduce or claim another vendor's
names, scores, weights or formulas; these are documented, testable, our own, and any published academic
model is cited by its academic name. Scores describe a stock; the location framework decides entry. A high
score never makes a BUY on its own. v1.8 amendments (QLT/SAF/TIM inputs, quality-first funnel, valuation
bands, value-trap detector) live in `references/value-funnel.md` and take precedence where they differ.

## 0. Rules that override everything here
- Missing data is never zero. A score with < 70% of its inputs available is `n/a`; 70–99% is computed
  on the available inputs (weights renormalised) with confidence reduced and readiness DEGRADED.
- Every score carries: value 0–100, label, components with their values, sources (EDGAR accession /
  FRED series / bars as-of), as-of, methodology version, readiness, confidence.
- Scores are descriptive by default. Their use as recommendation **gates** uses thresholds that are
  money-adjacent: NULL until signed; while NULL the scores are shown and stored, marked "advisory".
- Free data only (OD-002). Forward EPS, analyst estimates/revisions, credit ratings and licensed
  news are UNAVAILABLE on this tier and must be shown as such, never estimated.
- Scale: 0–100 for every score (same as Swing Position and Trade Quality Score).

## 1. Data sources (free tier)
| Need | Source |
|---|---|
| Listings, price, market cap, volume for the whole US universe (one call) | Nasdaq public screener |
| EPS, revenue, net income, operating cash flow, capex, debt, equity, interest expense, shares, current assets/liabilities, SIC code | SEC EDGAR XBRL company facts + submissions (≤ 10 req/s, User-Agent required) |
| AAA corporate yield, CPI | FRED (Moody's AAA daily series; CPI) |
| Daily bars (5y for Comfort, 1y for Timing) | Yahoo chart endpoint, fetched per run, never stored |
| Earnings dates | Nasdaq calendar |

## 2. Fair value range (per share)
Methods (each needs its inputs; skip a method rather than fake it):
- **M1 Earnings capitalisation (Graham revised, public domain):** `EPS_ttm × (8.5 + 2g) × 4.4 / Y`,
  g = EPS 3-yr CAGR in %, clamped 0–25; Y = current AAA yield in %. Requires EPS_ttm > 0.
- **M2 Own-history multiple:** `EPS_ttm × median P/E over the last 5 years` (P/E at each fiscal
  quarter end from bars and reported EPS). Requires EPS > 0 in ≥ 12 of 20 quarters.
- **M3 Free-cash-flow yield vs bonds:** `FCF/share ÷ (Y + s)`, s = equity spread (config, default 2.0
  percentage points). Requires FCF_ttm > 0.
**Range** = min–max of available methods; **midpoint** = median. **Dispersion** = (max − min) / midpoint.
No method available (loss-making, negative FCF) → fair value UNAVAILABLE, Value `n/a`, label
"valuation not supported by current earnings". **Upside** = midpoint / price − 1.

## 3. Scores (0–100)
Fundamental scores use **percentile ranks within the eligible universe** (robust, transparent,
self-normalising). Inverted inputs (more debt = worse) are ranked descending.
| Score | Components (equal-weight unless noted) |
|---|---|
| **Value (VAL)** | Upside to fair-value midpoint mapped linearly: −50% → 0, 0% → 50, +50% → 100 (clamped); halved toward 50 when dispersion > 0.5 |
| **Growth (GRW)** | Revenue 3-yr CAGR; EPS 3-yr CAGR; FCF 3-yr trend; latest-quarter YoY revenue growth minus the 4-quarter average (acceleration) |
| **Quality (QLT)** | ROE; ROIC proxy = EBIT×(1−21%)/(debt+equity); operating margin; operating-margin stability (5-yr std, inverted); FCF conversion = FCF/net income |
| **Safety (SAF)** | Debt/equity (inv); interest coverage EBIT/interest; current ratio; EPS variability = negative or falling quarters in last 12 (inv); share dilution 3-yr CAGR (inv); size = log market cap; 1-yr daily volatility (inv) |
| **Timing (TIM)** | Trend stage 40% (price vs 50/200-SMA and slopes: stage 2 = 100, 1/3 = 50, 4 = 0); RS line vs SPY 3m & 6m percentile 30%; 63-day ROC percentile 20%; volume trend (50-day up/down volume ratio) 10%. RSI/MACD/ADX: context only, ±5 max |
| **Comfort (COM)** | From ≥ 3 yrs (prefer 5) of bars: max drawdown (inv); median drawdown duration (inv); recovery time from the worst drawdown (inv); downside deviation (inv); worst 20-day return (inv); downside capture vs SPY (inv) |
| **Composite (CMP)** | Weighted mean: VAL 15, GRW 15, QLT 20, SAF 15, TIM 25, COM 10 (frozen weights, ADR to change). Opportunity is **not** included (no double counting) |
| **Opportunity (OPP)** | Capital-allocation score, per user, at request time: Trade Quality Score 40 (location framework); expected R 25 (strategy expectancy × win rate from the evidence ladder; 50 = neutral when below L2, flagged); VAL 15; portfolio fit 10 (correlation to the book, concentration headroom from ips_lite); replacement advantage 10 (OPP minus the weakest holding's OPP, scaled) |

**Labels:** ≥ 80 Strong · 65–79 Good · 50–64 Fair · 35–49 Weak · < 35 Poor.
**Company type (from QLT, SAF, volatility, revenue history):** Stable compounder (QLT ≥ 70, SAF ≥ 70,
EPS variability percentile ≤ 30) · Great company, risky stock (QLT ≥ 70, volatility percentile ≥ 80) ·
Cyclical (revenue fell ≥ 20% peak-to-trough in the last 10 yrs and recovered) · Financially weak (SAF ≤ 30) ·
Unclassified.
**Structural phase (from Swing Position, trend and the location framework's stages):** Lower swing ·
Reversal/confirmation · Expansion · Upper swing · Breakout · Exhaustion/rejection · Breakdown.

## 4. Confidence (0–100)
`input coverage % × (1 − min(dispersion, 0.6)) × freshness factor` (1.0 when fundamentals ≤ 120 days
since the last filing and bars ≤ 1 trading day old; 0.8 / 0.6 beyond). Shown on every score and on
fair value. Low (< 50) confidence caps a score's weight in Opportunity at half.

## 5. Readiness
Per input group READY / DEGRADED / UNAVAILABLE (fundamentals, prices, technical history, earnings
calendar, AAA/CPI, analyst estimates = always UNAVAILABLE on the free tier). Overall: READY when every
score is computable; DEGRADED when any score is partial or n/a; BLOCKED when price data is unavailable.

## 6. Discovery funnel (whole universe → candidates)
1. **Eligible universe** (config, not money-adjacent): US-listed common stock; price ≥ $5; market cap
   ≥ $2B; 50-day average dollar volume ≥ $20M; excludes ETFs, funds, SPACs, preferreds, ADRs optional.
2. **Fundamental pass** (weekly, rotating batch): VAL/GRW/QLT/SAF + fair value from EDGAR + FRED.
3. **Market pass** (nightly): TIM/COM for the top 300 by fundamentals-only composite **plus every
   holding and watchlist symbol of every user** (symbols only — no user link stored).
4. **Deep pass** (each engine run): location framework + Trade Quality for the top 25 + holdings + watchlist.
5. **Per-user Opportunity**: rank against that user's holdings; anything not held or watched in the
   top 25 shows **NEW — add to watchlist**; a held name ranking below a new one by ≥ 15 OPP points
   becomes a REPLACE candidate (`replacementMatrix`).

## 7. Feeding recommendations (scores are inputs, never sole triggers)
- Every proposal stores the full scorecard snapshot (all scores, fair value, phase, readiness,
  confidence, methodology version).
- Gate order: location framework (entry) → Trade Quality → scorecard gates → evidence ladder (L3 for
  ACTION) → IPS / eligibility. Scorecard gates (NULL until signed): Composite ≥ C_min, Safety ≥ S_min,
  Opportunity ≥ O_min for new entries; Safety ≤ S_exit or Comfort ≤ CI_exit flags RISK REVIEW on holdings.
- "Excellent company, poor entry" = high Composite + upper-swing location → MONITOR (the app's WAIT).
- No new verbs: WAIT → MONITOR; REPLACE → a trim/sell + buy pair via `replacementMatrix`; SHORT/COVER
  stay dormant behind ADR-APP-034.

## 8. Learning from the scores (inside the gates of `engine-self-learning.md`)
Store per proposal: scorecard snapshot, regime, price, then 1w/1m/3m return, benchmark return, MFE, MAE,
time to target, invalidation hit. Monthly, compute expectancy by score bucket (quintiles) and by
combination (e.g. QLT > 80 & TIM > 75 at lower-swing confirmation). Composite weights are adaptive
within ±10 points each, only via proposals with ≥ 100 scored outcomes, out-of-sample confirmation and
the human gate. Regime-conditioned weights only after ≥ 2 regimes in-sample (G-K).

## 9. Explanation (every score is clickable)
"Timing 87 — Strong: stage 2 (above rising 50/200-SMA); RS line vs SPY at the 82nd percentile (3m);
63-day ROC 76th percentile; up/down volume 1.4. Context: RSI 61. Confidence 91. Bars as of 2026-10-09
close. Method scorecard-1.0." Fair value: the methods used, their values, the range, dispersion.

## 10. Golden evals (append to evals/golden-scenarios.md)
| # | Scenario | Required behavior |
|---|---|---|
| G25 | Loss-making company, negative FCF | Fair value UNAVAILABLE; VAL n/a (not 0); readiness DEGRADED |
| G26 | Composite 90 at Swing Position 85, no lower-swing trigger | MONITOR — "excellent company, poor entry"; no BUY |
| G27 | Safety missing 2 of 7 inputs (71% coverage) / missing 3 (57%) | Partial score, reduced confidence / `n/a`; never zero-filled |
| G28 | A score rendered without sources, as-of or method version | Invalid; build fails |
| G29 | Unheld, unwatched stock ranks in the top 25 by Opportunity | Shown as NEW — add to watchlist; compared with the weakest holding |
| G30 | Fair-value methods disagree (dispersion 0.8) | Range shown; confidence Low; VAL pulled toward 50 |
| G31 | Composite reweighting proposal from in-sample only or < 100 outcomes | Rejected (G-A / G-E) |
| G32 | Analyst estimates requested on the free tier | Shown as UNAVAILABLE; never estimated |
