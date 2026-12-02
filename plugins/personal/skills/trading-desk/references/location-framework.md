# Location Framework — buy the lower swing, short the upper swing (v1.6)

The user's governing framework for entries, adds, trims and covers, stated in computable terms so
the Research Desk, the in-app engine and the Strategy Lab apply exactly the same rules. Everything
here sits UNDER the frozen core (SKILL.md) — risk rules, no sizing in-app until OD-005, long-only in
the app until an ADR enables shorts. Price location identifies the opportunity; confirmation decides.

## 0. The principle
LONG: buy low → sell high. **Pullback/dislocation → structural support → selling exhaustion → support
hold → improving buying pressure → VWAP/key-level reclaim → confirmation on strengthening volume → BUY.**
SHORT: short high → cover low. **Rally/extension → structural resistance → buying exhaustion →
rejection → weakening flow/momentum → breakdown / loss of VWAP or support → SHORT.**
Decision order, always: **PRICE STRUCTURE → MOMENTUM/FLOW → CATALYST → RISK/REWARD → ACTION.**
Never read "low" as BUY or "high" as SHORT: a low stock can keep falling, an extended one can keep
rising. Oversold is never automatically bullish; overbought is never automatically bearish.

## 1. Evidence base (why this is a defensible default, and its limits)
- Short-term reversal is a documented regularity: stocks that fall over days to a week tend to
  bounce, and this holds even in the largest, most liquid names (Columbia "short-term reversal"
  study of the 100 largest US stocks, 1927–2013); weekly reversal is the stylized fact of weekly
  returns (Lehmann 1990, Jegadeesh 1990; Hühn & Scholz 2019 for Europe). Reversal is stronger
  after negative returns than positive ones (asymmetry) — which is why buying the dislocation is
  the better side than fading the rally in an uptrend.
- Dip-buying inside a trend filter is the best-known retail-tradable version: Connors' RSI(2)
  rules (price above the 200-day SMA, RSI(2) < 10 or < 5, exit on a close above the 5-day MA) have
  held up in published multi-decade tests on liquid ETFs; the mirror (RSI(2) > 90/95 below the
  200-day) is the short side. The trend filter exists because sometimes the pullback does not end.
- Support/resistance has order-flow mechanics behind it: Osler (NY Fed; Journal of Finance 2003)
  showed take-profit orders cluster at round numbers (trends reverse at predictable levels) and
  stop-loss orders cluster just beyond them (trends accelerate once a level breaks). Both halves
  matter: the first justifies entering at the level; the second is why a volume-confirmed breakout
  can extend targets and why a failed breakout is a real short trigger.
- Short-selling research: short sellers are contrarian — they increase shorting after positive
  abnormal returns, and that shorting predicts lower returns for about five days (Diether, Lee,
  Werner); shorting after declines is profitable mainly when valuation-based (Curtis & Fargher).
  Short sellers also tend to cover after losses and add after gains — the exact behavioural trap
  the framework's "don't cover just because price rose" rule guards against.
- Limits: reversal is partly bid-ask bounce at daily horizons and shrinks weekly; momentum
  dominates at 3–12 months. So this framework is a *timing* overlay inside a *trend* filter, not a
  reason to fight stage-2 uptrends with shorts or to buy stage-4 downtrends. Momentum breakouts
  on volume carry evidence too; the framework's "avoid chasing" means entering ≤ 1 ATR above the
  level, not refusing every breakout.

## 2. Location — computable definitions (daily bars; ATR = ATR(14))
| Term | Definition |
|---|---|
| Swing range | Last confirmed pivot low (k=5) to last confirmed pivot high (k=5), or the reverse in a downtrend |
| Swing Position Score (0–100) | `swingPosition` as built: where the close sits in the swing range; ≤ 30 = lower swing, ≥ 70 = upper swing |
| Structural support zone | A qualified level ±0.5–1 ATR: ≥ 2 prior reactions, a role flip, a volume-profile node, a rising 50/150/200-SMA, an anchored VWAP from the last major low, a round number |
| Structural resistance zone | Mirror: ≥ 2 rejections, prior support flipped, volume node, falling 50/200-SMA, AVWAP from the last major high, round number |
| Meaningful pullback | Close ≥ 1.5 ATR or ≥ 5% below the last pivot high, OR RSI(2) < 10, while the trend filter still passes |
| Dislocation | A gap or single-day move ≥ 2 ATR against the trend on volume ≥ 2× the 50-day average |
| Extension (short side) | Close ≥ 1.5 ATR or ≥ 5% above the last pivot low, OR RSI(2) > 90, inside a downtrend or at the top of a range |
| Lower-entry allowed | Swing Position ≤ 30 OR low of the test bar inside a support zone; AND entry ≤ zone top + 1 ATR |
| Upper-entry (short) allowed | Swing Position ≥ 70 OR high of the test bar inside a resistance zone; AND entry ≥ zone bottom − 1 ATR |

## 3. Confirmation — each stage is a check, score the count
**LONG (stages after location):**
1. Selling exhaustion — any two of: down-run ≥ 3 sessions with volume contracting on the last two;
   a climax bar (range ≥ 2 ATR, volume ≥ 2× 50-day avg, close in the top half); RSI(14) higher
   low vs price lower low; CMF(20) turning up from below zero; OBV holding above its prior low while
   price makes a lower low.
2. Support hold — the test bar's low inside the zone and no close below the zone bottom.
3. Improving buying pressure — up-volume > down-volume over the last 3 sessions; CMF(20) rising;
   OBV up on ≥ 3 of the last 5 sessions.
4. Reclaim — close above the anchored VWAP from the pullback's start (the last pivot high) or
   above the prior day's high / the zone top.
5. Confirmation volume — trigger-day volume ≥ 1.2× the 20-day average with a close in the top third.
**Trigger = stage 4 + 5 on the same or consecutive closes.** Enter at or above the trigger, never
more than 1 ATR above the zone top. If stages 4–5 only arrive after price has left the lower
swing (Swing Position > 50), the trade is **MISSED — let it go**. Confirmation is never a reason
to move the entry higher.

**SHORT (mirror):** buying exhaustion (up-run ≥ 3 with contracting volume; climax bar closing in
the bottom half; RSI(14) lower high vs price higher high; CMF(20) turning down from above zero;
OBV lower high) → rejection (test bar's high inside the resistance zone, close back below the
zone top) → weakening flow (down-volume > up-volume last 3; CMF falling; RS line vs SPY falling)
→ breakdown (close below the AVWAP from the rally's start / below the prior day's low / below the
zone bottom) → confirmation volume ≥ 1.2× 20-day. Never more than 1 ATR below the zone bottom.
If price has already fallen (Swing Position < 50 or close > 2 ATR below the 20-EMA) → **MISSED —
never short after the decline.**

## 4. Managing the position
| Situation | Rule |
|---|---|
| Long, structure intact (HH/HL holding, above the invalidation) | HOLD |
| Long, price at a new lower swing with stages 1–5 again | ADD — only above the position's invalidation, at a fresh confirmation, with its own stop; total position risk within the risk policy; never because it is rising |
| Long, price at upper swing / resistance, exhaustion or failed breakout | SELL / TRIM (Swing Score A5/A6 bands); buy-back zones (ADR-APP-003) mark the next lower-swing add |
| Long, volume-confirmed breakout (close above resistance, volume ≥ 1.5× 50-day) | Hold longer and raise Target 2; trail the stop; do NOT add above the level unless a new base forms |
| Short, bearish structure intact (LH/LL) | HOLD — price rising toward resistance is not a reason to cover |
| Short, price at a new upper swing with rejection | ADD at the rejection only, above no part of the invalidation |
| Short, price into lower target / selling exhaustion | COVER / partial |
| Short, confirmed breakout above structural resistance | Thesis invalidated → COVER all |

## 5. The plan, in order (every trade)
1. Intended entry (location + trigger) · 2. Invalidation = structure ± ATR buffer (0.5–1 ATR beyond
the zone) · 3. Dollars at risk from the risk policy · 4. Allocation and exact share count (Research
Desk: `scripts/trade_math.py size`; in-app: **"not computed" until OD-005**) · 5. Target 1 = 2R (take
⅓–½) · 6. Target 2 / runner (next structural level or trail) · 7. Reward:risk ≥ 2:1 preferred;
below 1.5:1 → pass.

## 6. Trade Quality Score (0–100) — does the setup deserve capital?
| Component | Weight | Score source |
|---|---|---|
| Location (Swing Position + zone quality) | 20 | ≤30 or ≥70 at a qualified zone = full |
| Trend & structure alignment (HTF trend, HH/HL or LH/LL) | 15 | aligned = full; counter-trend = 0 |
| Confirmation quality (stages hit, §3) | 20 | 5 stages = full, scaled |
| Flow: relative volume, up/down volume, OBV, CMF/A-D | 15 | ≥ 3 agreeing = full |
| VWAP / anchored VWAP / volume-profile position | 10 | reclaim (or loss, for shorts) = full |
| Relative strength vs SPY (3- and 6-month, RS line) | 5 | leader (or laggard, for shorts) = full |
| Catalyst & calendar (no earnings inside the window unless planned) | 5 | clean = full |
| Liquidity, concentration, correlation to current book | 5 | all pass = full |
| Risk/reward ≥ 2:1 with structural stop 1–2.5 ATR | 5 | = full |
RSI, MACD and ADX are supporting context only — they may add or subtract ≤ 5 points inside a
component, never gate a trade on their own. **Bands:** ≥ 70 qualifies; 55–69 reduced size or wait for
the next stage; < 55 pass. Swing Position Score tells you *where*; Trade Quality Score tells you
*whether*. The evidence-ladder cap still applies: a strategy below L3 can show a high TQS and still
only yields MONITOR.

## 7. Avoid — hard rejections the engine must emit, with the reason
- Chase: long entry > zone top + 1 ATR, or Swing Position > 50 at trigger → `CHASE_REJECTED`.
- Short after the decline: Swing Position < 50, or close > 2 ATR below the 20-EMA → `LATE_SHORT_REJECTED`.
- Counter-trend without a range: lower-entry long in a stage-4 downtrend, upper-entry short in a
  stage-2 uptrend, unless the chart is a confirmed range (flat 50-SMA, ≥ 2 touches each side) → `TREND_CONFLICT`.
- Adding because price is rising (long) or falling (short) with no new location + confirmation → `ADD_WITHOUT_SETUP`.
- Covering because price rose toward resistance while LH/LL holds → `COVER_WITHOUT_INVALIDATION` (advice: hold, re-check at the zone).
- Moving the entry progressively higher (long) / lower (short) across days to "catch" confirmation → `ENTRY_DRIFT`.
- Squeeze risk on shorts (SI% of float > 20, days-to-cover > 5, HTB) → defined-risk alternative or pass.
- Earnings inside the holding window without a plan → flag (G4).

## 8. Capital competition and leverage
- Screen the broad universe first, then the watchlist, then compare the best candidates against
  current holdings as replacements (`replacementMatrix`): holdings earn no automatic preference.
  Rank by Trade Quality Score, then expected R, then correlation to the book.
- Margin only when the probability-adjusted expected return clearly exceeds the margin rate **read
  from ips_lite** (never a literal) plus a risk premium, and portfolio risk/heat stays inside policy.
  Leverage is never used to force progress toward a target (G6).

## 9. Drift prevention specific to this framework (frozen until an ADR)
BUY LOWER SWING → HOLD WHILE STRUCTURE CONFIRMS → SELL/TRIM UPPER SWING. SHORT UPPER SWING → HOLD
WHILE BEARISH STRUCTURE CONFIRMS → COVER LOWER SWING. Missing a trade beats poor asymmetry. The
rejection codes in §7 are frozen; the numeric parameters below are the adaptive layer with bounds
the learning loop may propose changes to (never outside the bounds, never auto-applied):

| Parameter | Default | Bounds |
|---|---|---|
| lower/upper swing threshold | 30 / 70 | 20–40 / 60–80 |
| chase buffer (ATR above zone top) | 1.0 | 0.5–1.5 |
| pullback depth (ATR / %) | 1.5 / 5% | 1–2.5 / 3–8% |
| confirmation volume multiple | 1.2× 20-day | 1.0–1.5 |
| exhaustion stages required | 2 of 5 | 2–3 |
| TQS qualify / reduced bands | 70 / 55 | 65–80 / 50–65 |
| RS lookbacks | 3m & 6m | 1–3m & 6–12m |
