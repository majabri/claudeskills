# SOC 2 — Playbook

A practical playbook for getting through a **SOC 2 examination** — Type 1, Type 2, the Trust Services Criteria, evidence over the observation period, working with the CPA firm, and what "good" looks like. Use this from any of the three lines; the 2nd line will spend the most time here.

## Scope caveat (read first)

**A SOC 2 report is issued only by an AICPA-licensed CPA firm.** Claude (and this skill) can do:

- Readiness assessment / gap assessment / pre-audit work
- Control narrative drafting
- Evidence-collection planning and review
- Mock audit / dry run against TSC
- Auditor-question dry runs
- Remediation planning
- Reading and reviewing a vendor's SOC 2 report (consumer side)

Claude (and this skill) **cannot**:

- Issue a SOC 2 report
- Sign as the CPA firm
- Replace an auditor's professional judgment

If someone asks Claude to "do their SOC 2 audit" — they need a CPA firm. Claude can do everything that *precedes* and *supports* the engagement.

## SOC 2 vs SOC 1 vs SOC 3 — get this right

- **SOC 1** — controls relevant to a service organization's customers' financial reporting (ICFR). Driven by SSAE 18. Not for security.
- **SOC 2** — controls relevant to security/availability/processing integrity/confidentiality/privacy. What most tech companies pursue. Driven by SSAE 18 + AICPA TSP Section 100 (Trust Services Criteria).
- **SOC 3** — general-use version of SOC 2. No detailed control testing, just an auditor's opinion. Marketing-friendly summary; not a substitute for SOC 2.

If a customer asks "show me your SOC 2," they mean SOC 2 Type 1 or Type 2. If they say "SOC 1," that's a financial-reporting context (rare in pure-play security/SaaS).

## Type 1 vs Type 2 — the time treatment

The single most-confused thing in SOC 2.

| | **Type 1** | **Type 2** |
|---|---|---|
| What it reports on | **Design** of controls at a **point in time** | **Design and operating effectiveness** over a **period** |
| Time treatment | A specific date ("as of Sept 30, 2026") | An observation period (typically 3-12 months) |
| First-timer path | Sometimes used as a stepping stone | The real goal; most customers want this |
| Effort | Lower — auditor checks design only | Higher — auditor samples evidence across the period |
| Validity | Point-in-time snapshot | Operating period |

**Most enterprise customers ask for Type 2.** Type 1 is sometimes used as a transitional artifact for new orgs ("we have a Type 1, Type 2 is in progress"), but the strategic destination is annual Type 2 reports.

**Observation periods** for Type 2 are typically 6 or 12 months. First-year Type 2 reports can be 3 months. After the first year, 12-month rolling periods become standard (so each year's report covers Year N).

## The five Trust Services Criteria (TSC)

A SOC 2 examination is scoped to one or more TSC. **Security is mandatory.** The other four are optional and added based on what the company commits to.

1. **Security (Common Criteria, CC)** — mandatory baseline. ~33 criteria across CC1-CC9.
2. **Availability** — system available for operation and use as committed (uptime, capacity, BCP/DR).
3. **Processing Integrity** — system processing is complete, valid, accurate, timely, authorized.
4. **Confidentiality** — info designated confidential is protected.
5. **Privacy** — personal information is collected, used, retained, disclosed, and disposed of in conformity with commitments.

**Common scope choices:**
- Security only — entry-level scope, common for first Type 2.
- Security + Availability — most common for SaaS with uptime commitments.
- Security + Availability + Confidentiality — common where customer data is core.
- Security + Privacy — if privacy commitments are central; some choose Privacy TSC over a separate ISO 27701.

**Adding a TSC adds work.** Don't pile them on. Pick based on customer demand and risk.

## Common Criteria structure (CC1-CC9)

Memorize the structure; it organizes everything else.

- **CC1 — Control Environment** (5 criteria) — tone at the top, integrity, ethics, board oversight.
- **CC2 — Communication and Information** (3 criteria) — policies, internal/external communication.
- **CC3 — Risk Assessment** (4 criteria) — risk identification, assessment, fraud risk, change risk.
- **CC4 — Monitoring Activities** (2 criteria) — ongoing and periodic evaluation of controls.
- **CC5 — Control Activities** (3 criteria) — selection/development of controls, including IT general controls.
- **CC6 — Logical and Physical Access** (8 criteria) — IAM, authentication, authorization, network security, physical.
- **CC7 — System Operations** (5 criteria) — monitoring, anomaly detection, incident response, BCP/DR.
- **CC8 — Change Management** (1 criterion) — managing changes to infra, data, software.
- **CC9 — Risk Mitigation** (2 criteria) — risk mitigation activities, vendor risk.

These 33 are the Security TSC. Availability adds 3 (A1.1-A1.3), Confidentiality adds 2 (C1.1-C1.2), Processing Integrity adds 5, Privacy adds many more (P1-P8).

## The path: readiness → Type 1 (optional) → Type 2

### Stage 1: Readiness / gap assessment

Run this 3-6 months before the Type 2 observation period starts.

1. **Scope the system description.** What service, what infrastructure, what people, what data, what subservice organizations. This becomes Section III of the report.
2. **Choose TSC.** Security mandatory; others by demand and risk.
3. **Map existing controls to TSC.** Walk each CC criterion (and each added TSC). Identify what control(s) you have. Mark gaps.
4. **Build the control matrix.** Control ID, description, CC criterion mapped, owner, evidence type, evidence cadence, system of record.
5. **Identify gaps and remediate.** Common: formal risk assessment doesn't exist (CC3), no formal incident response (CC7), inconsistent access reviews (CC6), informal change management (CC8), no vendor management (CC9.2).
6. **Operationalize evidence.** For Type 2, evidence has to be collected *continuously* across the period. Decide what's automated (logs, IAM exports, ticketing) vs manual (board minutes, training rosters, BCP tests).

**Deliverables:** gap report, remediation plan with dates, draft control matrix, draft system description, evidence-collection plan, draft policies if missing.

### Stage 2: Type 1 (optional)

If first time and customers are pressing, run a Type 1 as a transitional artifact.

1. **Pick the as-of date** (e.g., Dec 31, 2026).
2. **Engage the CPA firm.** Engagement letter, scope, fees, timeline.
3. **Provide controls in place at the as-of date.** Auditor inspects design.
4. **Auditor produces the Type 1 report.** Opinion is on *design suitability* at that date.

Type 1 buys you ~6-12 months with customers while you accumulate operating evidence for Type 2.

### Stage 3: Type 2

1. **Define the observation period.** Common: prior 12 months. First-time: 3-6 months acceptable.
2. **Continuous evidence collection across the period.** Automated where possible. Set evidence portal at start; load monthly.
3. **Auditor walkthroughs** — typically at the start, sometimes interim.
4. **Auditor sampling** — for each control, auditor samples N items from the period and tests. Sample sizes scale to frequency (daily controls → ~25; monthly → ~6; quarterly → ~2-3 with full population review).
5. **Findings (deviations / exceptions).** Each deviation is documented and management responds. *A single deviation does not fail the audit;* an aggregation of unresolved deviations affecting a CC criterion does.
6. **Report drafting** — Section I (auditor opinion), Section II (management's assertion), Section III (system description), Section IV (control activities + results), Section V (other info, optional).
7. **Final report issued** — typically 4-12 weeks after fieldwork ends.

## Evidence — what's collected, how, by whom

Evidence falls in categories. The 2nd-line compliance function owns the **evidence collection plan**; 1st-line control operators produce evidence as a by-product of doing their jobs; the 3rd line tests it independently.

**Categories:**
- **Policies and procedures** — versioned, dated, approved, communicated.
- **System configuration** — IAM exports, encryption settings, log retention configs.
- **Ticket / change records** — change tickets with approvals, access requests, incidents.
- **Logs and reports** — security logs, vuln scan reports, training completion reports, access reviews.
- **Meeting minutes** — board minutes for CC1 / governance, risk committee minutes for CC3, incident review for CC7.
- **Sampled records** — onboarding/offboarding for CC6, individual changes for CC8.

**Common evidence-collection failure modes:**
- Evidence exists but isn't *findable* during the audit (stored in a slack thread, in someone's email).
- Evidence is incomplete for the period (you started collecting halfway through).
- Manual evidence isn't dated/named/approved cleanly.
- Subservice organizations (cloud providers, etc.) aren't documented with carve-out or inclusion treatment.

**Automated evidence-collection tools** (Drata, Vanta, Secureframe, Tugboat Logic, etc.) help, particularly for technical controls. They don't replace the program; they instrument it. Be honest with auditors about what's auto-vs-manual; they'll ask.

## Common gaps (and how to remediate)

The same gaps show up in nearly every first-time SOC 2:

1. **CC3 risk assessment doesn't exist or isn't documented.** Remediate: do a real annual risk assessment (use `grc-risk` methodology), document, link to controls.
2. **CC1 board oversight unclear.** Remediate: board or audit-committee minutes covering security topics; documented charter.
3. **CC6 access reviews not consistent.** Remediate: quarterly access reviews with evidence; document the process; train reviewers.
4. **CC7 incident response is informal.** Remediate: written IR plan (NIST SP 800-61-aligned), tabletop exercises, documented incidents with timeline.
5. **CC7 monitoring is alert-driven, not evidence-driven.** Remediate: regular review of logs/dashboards/anomalies with documented results.
6. **CC8 change management lacks evidence of approval.** Remediate: enforce approval workflow in ticketing; sample monthly.
7. **CC9.2 vendor management is missing.** Remediate: vendor inventory, tiering, due-diligence reviews, contract clauses. Lean on `grc-risk` TPRM.
8. **A1 availability commitments not measured.** Remediate: uptime tracking, public status page, BCP/DR tested annually.

## Mock audit — how to run one

A mock audit pre-tests the program before the real one. Run 6-8 weeks before fieldwork.

1. **Pick a sample period** — last 90 days if Type 2 evidence is starting to accumulate; or a hypothetical period if Type 1.
2. **Walk every TSC criterion.** For each, name the control, the evidence, the system of record. Auditor will do this; you should too.
3. **Sample evidence as the auditor would.** Pull 25 random changes from the period — do they have approvals? Pull 10 access requests — were they approved by the right person? Pull the last 3 quarterly access reviews — were they done?
4. **Identify deviations.** Anything missing, incomplete, or inconsistent.
5. **Remediate or document.** Some deviations are findings to live with; some are fixable before the real audit. Prioritize.

## Reading a vendor's SOC 2 report

The consumer-side ask. When `grc-risk` is doing vendor due diligence, they hand you the vendor's SOC 2. Read it like this:

1. **Section I — opinion type.** Unqualified is what you want. Qualified or adverse is a red flag — read carefully.
2. **Type and period.** Type 2 over a 12-month period is the gold standard. Type 1 is "design only" — accept with caveats. Out-of-date reports (older than 12 months + bridge letter) are stale.
3. **Section III — system description.** Does the scope cover the service you actually use? If you use Vendor's product X but their SOC 2 covers Y, the report doesn't help you.
4. **Subservice organizations** — carve-out (most common) means they're not in scope; inclusion means they are. AWS/GCP/Azure are almost always carved out. That means you need *their* SOC 2 too, or accept the inherited risk.
5. **Complementary User Entity Controls (CUECs).** What you have to do for the vendor's controls to work. Often forgotten. Read them.
6. **Section IV — test results.** Are there exceptions? How many, in what controls? A handful of exceptions in CC6 access management is meaningful.
7. **Bridge letter.** If the report's period ended 4+ months ago, you want a bridge letter from the vendor stating no material changes since report end.

## Working with the auditor as the auditee

- **Pick the CPA firm carefully.** Specialization matters. Firms vary in scrutiny, responsiveness, and price. Get 2-3 quotes. Check that they're AICPA-licensed and do SOC 2 work routinely.
- **Be transparent about gaps.** Auditors find them anyway; pretending hurts trust and final report wording.
- **Manage the evidence portal disciplined-ly.** Naming conventions, dated, owner per item. Auditors love clean portals; hate hunting.
- **Don't argue with findings; respond with management response.** "We accept the finding and will remediate by X date" beats "We don't think this is a finding."
- **Expect the auditor to test for completeness, accuracy, and authorization** — the three CAA-style angles. For every control, they're asking: is this complete (all in-scope items)? accurate (data correct)? authorized (right approver)?

## Reporting and the AICPA SSAE 18 framework

SOC 2 examinations are governed by **AICPA SSAE 18 — Statement on Standards for Attestation Engagements** (specifically AT-C Section 105 and 205). The relevant criteria are the **AICPA TSP Section 100, 2017 Trust Services Criteria** (with subsequent points-of-focus updates).

The report has five sections (varies slightly):
- **I — Independent Service Auditor's Report** (the CPA firm's opinion).
- **II — Management's Assertion** (the company asserts their controls are designed/operating).
- **III — System Description** (what the service is, who it serves, how it works).
- **IV — Controls + Tests of Operating Effectiveness** (Type 2 only — the actual control-by-control results).
- **V — Other Information** (optional management commentary).

The opinion type in Section I is what matters most:
- **Unqualified** — clean opinion. Controls suitably designed and (for Type 2) operating effectively.
- **Qualified** — opinion with exceptions. Material issues identified but not pervasive.
- **Adverse** — controls are not suitably designed / operating effectively.
- **Disclaimer** — auditor unable to form an opinion.

## Quick checklist — am I ready for Type 2 fieldwork?

- [ ] Scope and TSC chosen and stable.
- [ ] System description drafted.
- [ ] Control matrix complete and approved.
- [ ] All CC controls operating across the observation period.
- [ ] Evidence collected continuously across the period.
- [ ] Quarterly access reviews documented for the full period.
- [ ] At least one annual risk assessment within the period.
- [ ] IR program with at least one documented incident or tabletop in the period.
- [ ] Change management evidence for all in-scope changes.
- [ ] Vendor management evidence for material vendors.
- [ ] Board / management review of security has happened with minutes.
- [ ] If Availability TSC: BCP/DR tested in the period.
- [ ] Subservice organizations identified, treatment (carve-out / inclusion) chosen.
- [ ] CUECs documented for downstream users.
- [ ] CPA firm engaged; engagement letter signed; kickoff scheduled.

When all of these are true, fieldwork is real. If any are gaps, that's the remediation plan.
