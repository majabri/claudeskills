# Audit Management — Playbook

A practical playbook for the **audit craft** itself, framework-agnostic. Covers internal audit (1st-party, 3rd-line), supplier audit (2nd-party), and certification/regulatory audit (3rd-party); the audit lifecycle from planning to follow-up; evidence management; control testing methodology; working with auditors as the auditee; and managing findings.

This file is the general playbook. For framework-specific audit work, use it *alongside* the framework playbook (`soc2.md`, `iso-27001.md`, `nist-assessment.md`).

## Audit types — get this terminology right

Auditors and auditees use specific terms. Use them too.

| Term | Who's auditing whom | Example |
|---|---|---|
| **1st-party audit** | Org audits itself (internal audit) | ISO 27001 Clause 9.2 internal audit; quarterly internal control testing |
| **2nd-party audit** | A customer or partner audits a supplier | Bank audits a fintech vendor; enterprise customer audits a SaaS provider |
| **3rd-party audit** | An independent organization audits to issue an external opinion | SOC 2 CPA-firm audit; ISO 27001 certification body audit; PCI QSA assessment |

Inside an organization, audit work also maps to the **Three Lines model**:

- **1st-line "audit"** isn't strictly an audit — it's self-assessment / self-testing. Useful, not the same as independent assurance.
- **2nd-line "audit"** is monitoring and challenge — the compliance function reviewing whether the 1st line is doing what policy says. Independent of operations, not independent of management.
- **3rd-line audit** is **internal audit** — independent of management, reports to the audit committee. The structurally independent line.

The terminology gets sloppy in practice ("our internal audit team" can mean any of the three depending on org structure). Always confirm what someone means.

## The eight bedrock principles, applied to audit work

1. **Know which line you're on.** Internal audit (3rd line) cannot remediate findings — it tests and reports. 2nd line can monitor and challenge but doesn't have audit-committee-level independence. Conflating loses the value of independent assurance.
2. **Risk-model before you control — and before you audit.** Audit planning is risk-based. The audit universe is prioritized by risk and materiality. Don't audit everything equally; audit what matters most.
3. **Verify evidence; do not accept claims.** This is the *defining principle* of audit work. Walkthroughs are not testing; testing requires sampling, examining, re-performing.
4. **Risk-based prioritization.** Findings are not equal. A "high" rating means materially adverse impact; "low" is informational. Don't dilute high ratings by overusing them.
5. **Defense in depth.** Audits sample — they don't (and can't) test everything. The audit produces *reasonable assurance*, not certainty. Layer audits (annual internal, periodic external) for depth.
6. **Least privilege & separation of duties.** Audit work *enforces* separation of duties (e.g., testing whether the same person can both initiate and approve a payment). The audit function itself is structural separation.
7. **Document the decision and the evidence.** Workpapers are the audit's product. Every conclusion needs supporting evidence, every test needs documented procedure and result.
8. **Point-in-time assurance is a lie.** An audit reports on a period that's already past. Findings remediated 6 months ago may have re-emerged. Reliance on audit reports has limits; continuous monitoring matters.

## The audit lifecycle

Five phases. Applies whether you're the auditor or the auditee.

```
[1. Planning] → [2. Fieldwork] → [3. Reporting] → [4. Remediation] → [5. Follow-up]
                                                                          ↓
                                                                  (Loop back to 1)
```

### Phase 1: Planning

**As the auditor:**
- Define audit scope (period, processes, systems, business units).
- Risk-assess the audit subject; identify key risks and key controls.
- Develop audit objectives ("we will assess whether X").
- Build the audit program: procedures, sample sizes, evidence to collect.
- Identify resources, timeline, deliverables.
- Issue an engagement letter (external) or audit notification (internal) with scope, dates, contacts.

**As the auditee:**
- Confirm scope, period, contacts.
- Identify a single point of contact (the "audit lead" from your side).
- Pre-stage evidence in an organized location (audit portal, shared drive).
- Brief control owners on what to expect.
- Surface known issues proactively — auditors find them anyway; flagging builds trust.

**Don't skip planning.** Most painful audits suffer from poor planning, not poor execution.

### Phase 2: Fieldwork

**As the auditor:**
- **Walkthroughs first.** For each in-scope control, interview the owner and walk through how it operates. Document.
- **Testing.** For each key control, sample N items from the period and test. Document procedure, sample, test result.
- **Examine, interview, test** (the E/I/T trio — same as NIST 800-53A).
- Document each test in workpapers: control, procedure, sample, result, conclusion.
- Identify deviations; escalate significant findings as they emerge (don't surprise the auditee at the end).

**Sample sizes scale with control frequency:**
- Daily-occurring controls: ~25 samples typical.
- Weekly: ~12.
- Monthly: ~6.
- Quarterly: ~2-3 plus review of full population.
- Annual: 1 (the population).

These are rules of thumb; real auditors adjust for risk and prior reliability.

**As the auditee:**
- Provide evidence promptly and completely.
- For each evidence request, confirm what's being asked, deliver in the format wanted, log in the evidence portal.
- Make control owners available for walkthrough interviews.
- Treat each evidence request as a chance to look organized; sloppy responses raise scrutiny.
- Don't argue findings in fieldwork — capture them, respond in management response.

### Phase 3: Reporting

**As the auditor:**
- Draft findings: condition (what we found), criteria (against what), cause (why), effect (impact), recommendation.
- Categorize findings by severity. Common scale: **High / Moderate / Low** or **Material / Significant / Other**. Each org has a convention.
- Deliver a **draft report** to management; receive management responses.
- Issue the **final report** with management responses incorporated.
- For external audits, the report has formal sections (e.g., SOC 2 Sections I-V; ISO certification body report).
- For internal audits, report to the audit committee.

**Management response** is the auditee's commitment: accept the finding (and remediate by a date, owned by a name), partially accept (with explanation), or dispute (rare; with justification).

**As the auditee:**
- Review draft findings carefully; clarify factual errors; do not argue interpretation in writing (that's a fight you'll lose).
- Write thoughtful management responses with concrete remediation plans and owners.
- Escalate significant findings to leadership before report goes final.

### Phase 4: Remediation

**As the auditee** — this is your phase.
- Each finding gets an owner, a remediation plan, a target date, and a re-test trigger.
- Track in a single system (issue tracker, GRC tool, spreadsheet).
- Status reviews — typically monthly with leadership for material findings.
- When complete, document evidence of remediation. Re-test (or have audit re-test) to confirm.

**Watch for "remediation theatre"** — closing findings without actually fixing the underlying issue. Auditors will spot this in follow-up.

### Phase 5: Follow-up

**As the auditor:**
- Re-test remediated findings to confirm they're closed.
- Track aging of open findings; escalate persistently overdue items.
- Trend analysis: are the same kinds of findings recurring? That's a systemic issue.

**As the auditee:**
- Be transparent about which findings are closed, in-progress, or stalled.
- Don't game closure dates — pushing dates without progress damages credibility.

## Evidence management

The auditee's craft. Get this right and audits go smoothly.

### Principles

- **Single source of truth.** One evidence portal / shared drive / GRC tool. No emailed PDFs.
- **Naming conventions.** `<control-id>_<evidence-type>_<date>_<period>.{ext}` or similar. Consistent.
- **Dated and approved.** Every artifact has a date and (where applicable) approver.
- **Versioned.** Policies and procedures need version history.
- **Retrievable.** Auditor asks for "the access review evidence for Q2 2026" — you can find it in 30 seconds.
- **Period-aligned.** Type 2 audits need evidence across the period; spot evidence at one moment isn't the same.

### Evidence types (with examples)

- **Policies and procedures** — versioned docs, approved by named person on a date.
- **System configurations** — IAM exports, security tool configs, encryption settings, log retention.
- **Ticketing/workflow records** — change tickets with approvals, access requests, incidents.
- **Logs and reports** — security logs, scan reports, training completion, access reviews.
- **Meeting minutes** — board, committees, governance reviews.
- **Screenshots** — point-in-time configuration confirmation. Date-stamped.
- **Sample records** — individual items pulled for testing (a change ticket, an offboarding).

### Automation

GRC platforms (Drata, Vanta, Secureframe, Hyperproof, AuditBoard, OneTrust, ServiceNow GRC, LogicGate, Archer, etc.) automate evidence collection for technical controls. Useful, not magical. The program still needs an owner. Auto-collected evidence is examined too; auditors verify what's behind the dashboard.

### Common evidence pitfalls

- Evidence in Slack threads or email — not retrievable, not audit-ready.
- Evidence collected only at audit time, not throughout the period — fails Type 2 / operating effectiveness.
- Mixed-period evidence — controls "implemented" mid-period; for the part of the period before, controls were missing.
- Anonymized evidence that loses control-relevant info.
- Evidence that proves the wrong thing — e.g., "everyone got training" doesn't prove "the right training was given to the right people."

## Control testing methodology

For internal audit (3rd line) and 2nd-line monitoring. Aligns with NIST 800-53A and audit-profession standards (IIA IPPF, AICPA AT-C).

### The four test methods

1. **Inquiry** (interview) — ask the control owner. Weak alone; supports other methods.
2. **Observation** — watch the control being performed. Real-time but not retrospective.
3. **Examination / inspection** — look at documents, records, configurations.
4. **Re-performance** — re-do the control yourself to verify the result.

Strength order: inquiry < observation < examination < re-performance.

A real control test typically combines two or more methods.

### Sampling

- **Random sampling** — pull randomly from the population. Good for routine, high-volume controls.
- **Judgmental sampling** — pick deliberately based on risk (high-risk transactions, end-of-period, new vendors). Good for low-volume, high-risk controls.
- **Stratified sampling** — segment the population and sample within strata.
- **Full population** — for low-volume populations (e.g., 3 quarterly access reviews → test all 3).

Sample size based on control frequency, prior reliability, and risk.

### Designing the test

For each control:
1. **What is the control supposed to achieve?** (control objective)
2. **What does it do?** (control activity — manual or automated, preventive or detective)
3. **How will I know it operated?** (evidence)
4. **What's a failure?** (deviation criteria)
5. **What's the test procedure?** (E/I/T combination + sample size)
6. **What's the conclusion if X out of N samples fail?** (often: zero deviations = passed; any deviations = root cause analysis + finding)

### Test results — what they mean

- **Passed (no exceptions).** Control operating effectively in tested period.
- **Passed with observation.** Operated, but inefficiencies or minor process issues noted.
- **Failed — deviation rate too high.** Material non-conformity. Finding.
- **Inconclusive — evidence insufficient.** Cannot opine; expand testing or note in report.
- **Not applicable.** Population did not occur in period (e.g., no incidents → no IR test).

## Finding categorization and severity

Common scales:

**For external audits (SOC 2 / ISO):**
- **Material weakness** (SOC 2) / **Major non-conformity** (ISO) — significant impact; can affect opinion / certification.
- **Significant deficiency** (SOC 2) — meaningful but not material.
- **Minor non-conformity** (ISO) — manageable; remediation expected.
- **Observation** (both) — not a finding; suggestion.

**For internal audits:**
- **High** — material adverse impact; immediate attention; reported to audit committee.
- **Moderate** — significant; tracked; senior management attention.
- **Low** — informational; remediated routinely.

**Honesty in severity.** Inflating ratings to get attention destroys credibility over time. Deflating ratings to avoid pain damages the audit function's value. Call findings what they are.

## Common audit pitfalls — both sides

### As the auditor

- **Going too deep on low-risk controls.** Time-box low-risk controls; spend the budget on high-risk ones.
- **Failing to follow up on prior findings.** Aging open findings is itself a red flag.
- **Reporting facts without context.** A finding without effect/impact is hard to act on.
- **Becoming the remediator.** 3rd-line audit doesn't fix things — it identifies. Crossing the line damages independence permanently.

### As the auditee

- **Surprises during fieldwork.** "We forgot we had that subservice org" surfaces late. Plan the system description.
- **Defensiveness.** Treating auditors as adversaries makes the audit harder, the report worse, and the next year worse still.
- **Game-playing on findings.** Arguing semantics on findings burns trust and rarely changes outcome.
- **Treating audit as one-time event.** Continuous compliance is cheaper than annual rush.
- **Not learning from findings.** Same findings year over year is a governance problem.

## Working with external auditors — practical tips

- **Pick the firm carefully.** Quality, specialization, responsiveness, fee. Get 2-3 quotes. Reference-check.
- **Negotiate scope clearly.** What's in, what's out, what's optional. Scope creep mid-engagement is expensive.
- **Set a cadence.** Weekly status during fieldwork. Pre-scheduled walkthroughs.
- **Run an evidence portal.** Auditors love clean portals.
- **Brief executives on findings *before* the report goes final.** Surprises at the audit committee are bad for everyone.
- **Use the auditor's relationship across the year.** Quick questions, bridge letters, advisory (where independence permits).

## Audit governance — the institutional layer

For organizations large enough to have a formal audit function:

- **Audit charter** — defines internal audit's authority, independence, and scope. Approved by the audit committee.
- **Audit committee** — board sub-committee receiving internal and external audit reports. Independent directors only in most regimes. The "client" of internal audit.
- **Chief Audit Executive (CAE)** — heads internal audit; reports administratively to a senior executive but functionally to the audit committee.
- **Audit universe / plan** — risk-based annual plan covering all material areas across a multi-year cycle. Approved by audit committee.
- **External auditor independence** — many regimes require rotation of audit partner (e.g., every 5-7 years) and limit non-audit services.

In banks and regulated entities, regulators may inspect the internal audit function itself.

## Quick reference — auditee audit prep checklist

- [ ] Auditor engaged; scope, period, fees confirmed.
- [ ] Single audit lead designated.
- [ ] Evidence portal stood up; folder structure aligned to framework.
- [ ] Control owners briefed; calendar holds for walkthroughs.
- [ ] System description / scope statement drafted.
- [ ] Evidence collected and indexed across the period.
- [ ] Known issues documented with management response plan.
- [ ] Prior-year findings status update prepared.
- [ ] Pre-fieldwork mock audit completed.
- [ ] Executive briefing scheduled for draft-report stage.
- [ ] Audit committee notified (for internal/3rd-line) of upcoming audit.

## Quick reference — auditor field-prep checklist

- [ ] Engagement letter / audit notification issued.
- [ ] Risk-based scope confirmed.
- [ ] Audit program drafted (procedures, sample sizes, evidence).
- [ ] Workpaper template set up.
- [ ] Kickoff meeting scheduled with auditee.
- [ ] Prior-year findings reviewed for follow-up testing.
- [ ] Subject matter expertise lined up (if specialized testing needed).
- [ ] Independence confirmed (no recent involvement in operations).
- [ ] Reporting deadlines confirmed with stakeholders.
