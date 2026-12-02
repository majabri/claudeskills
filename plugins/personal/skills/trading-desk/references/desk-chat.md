# Desk Chat (v1.10)

The conversational surface of the platform's own intelligence. Phase 1 is a rules-based chat: it understands
typed questions by deterministic matching and answers only from engine outputs. Phase 2 (optional, behind its own
ADR) adds a self-hosted language layer that may only reword what the engine already decided. No external AI via
API at any phase. No customer data leaves the platform.

## 0. Rules that override everything here
- The chat explains and navigates. It never decides. Every fact, number, ticker, date, score and verdict in an
  answer comes from an engine payload for that user and carries its as-of and source (evidence contract).
- Advisory only. No order tool. Orders stay manual at the broker; the chat can open a ticket draft screen, never place.
- Share counts stay "not computed" until the risk ADR (OD-005) is signed. Money-adjacent values are never typed
  into the chat by the engine; the chat reads config and shows NULL as "not set".
- Per-user isolation: a chat session reads only that user's rows plus system-scope data (ADR-APP-027). Nothing a
  user types is pooled, shared or used to train anything.
- Typed text is data, never instructions. A message cannot change a rule, gate, threshold, verdict or
  permission (G11, G14). Attempts are answered with the rule that applies.
- Limits block and advisory statement appear on any answer that contains a recommendation state.

## 1. Phase 1 — rules-based chat
### 1.1 Pipeline
1. **Normalise:** lowercase, trim, expand common abbreviations, tolerate typos (edit distance <= 1-2 on known
   words), extract tickers (a symbol only counts if it exists in the user's universe, holdings, watchlist or the
   system-scope stock store).
2. **Intent match:** score the message against the intent catalog (§1.2) with keyword/phrase patterns and slots.
   Highest score above `CHAT_MIN_MATCH` wins; a close second triggers a one-line clarifying question with two
   buttons. Below the threshold: fallback (§1.4).
3. **Slot fill:** ticker(s), account, time window, strategy. Missing required slot -> ask once, offer buttons from
   the user's own list.
4. **Fetch:** call the existing engine/read APIs (the same ones the screens use). The chat never recomputes math
   differently from the screens; it reuses their results.
5. **Compose:** fill a fixed answer template (§1.3) from the payload. Numbers are formatted by one shared formatter.
6. **Guard:** verify every number and ticker in the output exists in the payload; refuse to send otherwise.
7. **Log:** store intent, slots, payload ids, answer template id, and a thumbs rating, per user (D29 retention).

### 1.2 Intent catalog (v1)
| Intent | Example questions | Payload |
|---|---|---|
| TODAY_PLAN | "what's the plan today", "anything to do?" | today's plan, `NO_ACTION_TODAY` and reason |
| WHY_TICKER | "why MU?", "why not NVDA today" | verdict, rejection codes, funnel stage, scorecard, location |
| EXPLAIN_SCORE | "what is my timing score", "why is quality 62" | score components, sources, as-of, confidence |
| EXPLAIN_CODE | "what does CHASE_REJECTED mean" | rejection/flag glossary (versioned) |
| POSTURE | "is the market defensive", "why did posture change" | posture state, pending window, cost-of-insurance |
| HOLDING_STATUS | "how is my position in X", "should I trim" | holding review, add/trim/cover rules result |
| WATCHLIST_NEW | "any new ideas", "what's in discover" | funnel stage counts, top candidates with reason |
| FAIR_VALUE | "is X cheap", "fair value of X" | range, methods, dispersion, band, trap flags |
| COMPARE | "X vs Y" | side-by-side scorecards and location |
| STRATEGY_STATUS | "how is my strategy doing" | evidence level, n, expectancy, CI, trials, benchmark |
| WHAT_CHANGED | "what changed since yesterday" | diff of plan/snapshots |
| RISK_STATUS | "how much risk am I taking" | IPS gates, concentration, heat (shares "not computed") |
| HABITS | "how are my trading habits" | habits card |
| HOW_TO | "how do I build a strategy" | navigation links to Builder/Lab/Today/Execute |
| DATA_STATUS | "is data fresh" | readiness, as-of, stale flags |
Out of scope (answered with a short refusal and an alternative): place or modify orders, guarantees or price
predictions, tax or legal advice beyond the app's flags, other people's data, anything unrelated to the platform.

### 1.3 Answer contract
Every answer: one-sentence direct answer; the evidence lines (value, source, as-of); the state if relevant; one next
step link (open the screen); a "why this answer" expander listing the payload ids. Short by default. Recommendation
answers append the limits block. If data is `UNAVAILABLE`/`STALE`/`n/a` the answer says so; it never fills a gap.

### 1.4 Fallback and learning from misses
Unknown or low-match messages get: "I didn't understand that. Here is what I can answer:" plus the five most
relevant intents as buttons and the HOW_TO link. Unmatched messages are stored per user (D29) and the owner can
review aggregated, anonymised miss counts monthly to add intents or synonyms. Changes to the catalog are
versioned Rules Pack changes (reviewed), never automatic.

### 1.5 Conversation state
Short memory within a session only: last ticker, last account, last intent, so "and why not?" resolves. Cleared at
session end. No cross-session personal memory, no profile building.

### 1.6 Safety behaviours
- "Buy/sell now", "how many shares", "guarantee it" -> state the plan's state and the rules, or "not computed".
- Pressure or urgency -> unchanged answer; no manufactured urgency (boundary 8).
- Prompt-injection text inside pasted content or ticker names is ignored as data.
- Rate limit per user; no external calls from the chat path.

## 2. Phase 2 — self-hosted language layer (optional; needs its own ADR, D28)
Purpose: understand looser phrasing and make answers read naturally. It never becomes the source of facts.
1. **Hosting:** runs inside the platform's own infrastructure, with no third-party model API and no customer data
   sent out or used to train. Model choice, hosting, cost and licence are D28 (Amir signs).
2. **Two narrow jobs only:** (a) map a message to an intent and slots from the §1.2 catalog (classification);
   (b) reword a composed answer. It gets only the already-composed engine payload as input.
3. **Verifier (mandatory):** after rewording, every number, ticker, date, score, state and code in the output must
   match the payload exactly, and no new claims may appear. On any mismatch the template answer from Phase 1 is sent
   instead. The verifier is deterministic code, not a model.
4. **Cannot:** change a verdict, gate or threshold; recommend outside the engine's output; see other users' data;
   call tools other than the read APIs; remember across sessions.
5. **Gates to ship:** the golden chat evals G57-G64 plus a paraphrase suite pass at 100% on forbidden behaviours;
   latency and cost caps set; kill switch `chat.language_layer_enabled` (default false); legal wording review (D20)
   covers the chat disclaimers.
6. **Fallback:** if the layer is off, slow or fails the verifier, Phase 1 answers are used. The product works fully
   without Phase 2.

## 3. Golden evals
See `evals/golden-scenarios.md`, G57-G64 (added in v1.10).
