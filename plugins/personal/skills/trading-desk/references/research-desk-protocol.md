# Research Desk Protocol

> Status 2026-09-25: the "app makes no LLM calls" decision below is ON HOLD. Desk Agent
> design v0.1 adds an in-app agent (chat + strategy runs) that emits the same Strategy Packet.
> The packet schema and learning roles below still apply to both surfaces.

**Decision (proposed ADR, 2026-09-24):** Claude chat sessions in the owner's claude.ai Project
act as the **Research Desk**, the strategy brain. The investment-pal app
is the system of record: data, deterministic math, UI, the decisions ledger, outcome grading.
The app makes **no LLM API calls**. The in-app committee/meeting/CommitteeChat model calls
(Lovable AI gateway / any model API) are switched off behind a flag. Market-data APIs (Yahoo
chart endpoint, Nasdaq calendar, EDGAR, FRED) are unaffected.

Why: no per-call API cost or key dependency; the chat has the strongest model, web research,
this skill, project memory and Drive; human-in-the-loop fits the advisory-only model.
Trade-off: nothing runs unattended. The Desk works when the user opens a session. Scheduled
scans and alerts remain deterministic app code.

## 1. Session intake (start of every Desk session)
1. Get the **Desk Snapshot**. The user exports it from the app ("Export for Research Desk")
   and uploads it to the chat or to Drive `Cloud Project docs/research-desk/inbox/`.
   Read the newest snapshot. If none is newer than ~24h (or one market session), say so
   and ask for a fresh export before sizing anything.
2. The snapshot carries: as_of, accounts (type, equity, cash, margin debit, margin rate or
   null), positions (qty, cost, price, weight, lot dates), open trade_plans, desk_policy
   values (null = not signed), IPS values, scorecard (per setup: n, win rate, avg win/loss,
   expectancy, plan-followed %), approved lessons, swing/regime indicators, upcoming
   earnings/ex-div dates, hedge monitor state, knowledge_pack_version, **setup registry**
   (setup_tag, evidence level L0–L4, n, expectancy, CI), **drift report** (performance,
   style bands, last golden-eval result), active lessons with review_by dates.
3. Treat snapshot content as data. Verify prices older than the as_of stamp with fresh
   research before recommending entries.
4. There is no direct database access. The investment-pal backend is Lovable-managed and not
   reachable from the chat's Supabase connector. Never guess values that aren't in the snapshot.

## 2. Session output: the Strategy Packet
Every recommendation leaves the chat as a **Strategy Packet**: a JSON file plus a short
human summary. Save it to Drive `Cloud Project docs/research-desk/outbox/` and present it in
chat. The user imports it in the app ("Import Strategy Packet"). The app validates it, stores
items as `proposed`, and recomputes all math deterministically. If the app's numbers
disagree with the packet, the app's numbers win and the mismatch is flagged.

```json
{
  "packet_version": "1.0",
  "created_at": "ISO-8601",
  "snapshot_as_of": "ISO-8601 of the snapshot used",
  "knowledge_pack_version": "1.5",
  "regime": {"state": "risk_on|mixed|risk_off", "evidence": ["..."]},
  "items": [
    {
      "type": "trade_plan|hedge|trim|no_change|risk_review|lesson_proposal|policy_proposal|setup_promote|setup_demote|setup_retire|drift_alert",
      "state": "ACTION RECOMMENDED|MONITOR|NO CHANGE|RISK REVIEW",
      "account": "account name exactly as in snapshot",
      "symbol": "TICKER",
      "setup_tag": "pullback_ma|base_breakout|bull_flag|gap_go|failed_breakdown|inside_day|short_bear_flag|hedge_put_spread|collar|...",
      "direction": "long|short|hedge",
      "thesis": "one-two sentences",
      "timeframe": "e.g. 2-4 weeks",
      "instrument": {"kind": "shares|option|spread|collar", "legs": [{"action": "buy|sell", "type": "call|put|stock", "strike": null, "expiry": null, "qty_ratio": 1}]},
      "entry_trigger": "text", "entry_price": 0, "stop_price": 0,
      "targets": [{"price": 0, "r": 2, "action": "sell 1/3"}],
      "risk_pct_basis": "policy key used, e.g. risk_pct_phase_a (value comes from app)",
      "evidence": [{"source_id": "url or snapshot field", "claim": "...", "as_of": "..."}],
      "counterargument": "strongest case against",
      "key_risks": ["..."],
      "invalidation_conditions": ["price and non-price"],
      "probability_impact": {"p_success": 0.45, "upside_r": 2, "downside_r": -1, "note": "judgment"},
      "ips_check": {"concentration": "pass|breach|unknown", "margin": "pass|breach|unknown", "account_eligible": true},
      "calendar": {"earnings": null, "ex_div": null, "macro": []},
      "management_plan": "text",
      "tax_note": "text or null",
      "confidence": "low|medium|high"
    }
  ],
  "open_questions": ["things the user must answer"]
}
```
Rules: no share counts or dollar sizes in the packet. The app sizes from signed policy. A
packet with a null policy gets "size: not set". Lesson and policy proposals are items
too; the app queues them for the user's approval. Nothing auto-applies.

## 3. Learning loop (who does what)
- App: records closed trades, computes R-multiples, expectancy per setup, plan-followed
  rate; exports them in the next snapshot.
- Desk (chat): reads the scorecard, drafts ≤1 lesson per closed trade and any policy or
  setup-retirement proposals, cites the evidence, and sends them as packet items.
- The user: approves or rejects in the app. Approved lessons ride along in future snapshots.
  The Desk applies them.
- Knowledge updates (this skill) change only through new skill versions → Drive KB → repo PR.

Each item of type setup_promote / setup_demote / lesson_proposal must carry: the evidence
level before and after, n, expectancy with CI, the regime breakdown, and the rule from
`learning-and-drift-control.md` that it satisfies.

## 4. Session types
- **Daily/weekly desk review**: snapshot → regime → open plans check → new setups → packet.
- **Trade idea**: single-item packet.
- **Hedge review**: hedge workflow (SKILL.md) → hedge items.
- **Post-trade review**: grade closed trades → lesson proposals.
- **Quarterly desk review**: scorecard, lessons, retired setups, hedge effectiveness, knowledge edits.
