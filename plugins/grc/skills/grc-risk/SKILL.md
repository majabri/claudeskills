---
name: grc-risk
description: Use this skill for enterprise and operational risk management work across all three lines of defense. Covers risk assessment methodologies (qualitative scoring, quantitative/FAIR), risk registers, risk appetite and tolerance, ISO 31000, COSO ERM, board risk reporting, third-party/vendor risk management (TPRM, SIG questionnaires, SOC 2 attestation review, supply chain risk), and business continuity (BCP, DR, BIA, resilience planning). Triggers on phrases like "risk assessment," "risk register," "risk appetite," "inherent vs residual risk," "FAIR analysis," "enterprise risk," "risk treatment," "vendor risk," "TPRM," "SIG," "vendor questionnaire," "supply chain risk," "BCP," "disaster recovery," "BIA," "RTO," "RPO," "resilience." Use when the work is risk-specific — quantifying and managing uncertainty itself. For technical security use grc-cyber; for framework compliance use grc-compliance; for privacy use grc-privacy.
---

# `grc-risk` — Risk Management

Risk-specific work, across all three lines of defense. This domain is about *quantifying and managing uncertainty* itself — distinct from implementing security controls (cyber), running compliance audits (compliance), or operating privacy programs (privacy). Risk Management is the function that translates between the technical/operational details and management's decision about how much risk is acceptable.

## The eight bedrock principles (mirrored from umbrella)

1. **Know which line you're operating from.** 1st-line risk work (the business owning its risks) is different from 2nd-line risk work (the ERM function maintaining the risk register and challenging the 1st line) and 3rd-line work (auditing whether the risk management process works).
2. **Risk-model before you control.** This is the *core craft* of this domain. Without a clear risk model — assets, threats, vulnerabilities, likelihood, impact — risk management becomes a feelings-based scoring exercise.
3. **Verify evidence; do not accept claims.** Claimed mitigations need verification. "We have a control for that" is not the same as "the control is operating and effective."
4. **Risk-based prioritization.** This is what risk management *is*. The job is not to drive risk to zero (impossible, often unwise); it's to drive risk to *within appetite*.
5. **Defense in depth; assume breach.** Account for residual risk after controls. Inherent risk × control effectiveness = residual risk. Be honest about how much controls actually reduce risk.
6. **Least privilege & separation of duties.** Applied to risk decisions: who has the authority to accept what level of risk? Material risk decisions should sit with the right level of management and the board, not the team that creates the risk.
7. **Document the decision and the evidence.** Risk acceptance, transfer (insurance, contract), mitigation, avoidance — every treatment decision needs a name, date, rationale, and review trigger. "We forgot why we accepted that risk" is a board-level failure.
8. **Point-in-time assurance is a lie.** Risk registers go stale faster than almost any other GRC artifact. Threats evolve, controls drift, business changes. Build in continuous risk monitoring, KRIs (key risk indicators), and refresh triggers (material change, incidents, new business activity).

## The three lines applied — risk management

**1st line — own the risk in the business.** Business units, operational teams, and process owners own the risks they create. They identify risks, assess them, treat them, and report to 2nd line. This is sometimes called "risk ownership" — the principle that the people creating the risk are accountable for managing it. Tone: operational, business-aware.

**2nd line — the ERM function.** Enterprise Risk Management (or risk function) owns the risk framework: how risks are identified, scored, escalated, accepted. Maintains the consolidated risk register. Sets the risk appetite (board-approved) and risk tolerance. Aggregates risk across business units. Reports to executives and the board. Challenges 1st-line risk assessments and treatments. In banks, this includes Operational Risk, Credit Risk, Market Risk, Liquidity Risk functions — often separate but coordinated. Tone: framework-setting, aggregating, challenging.

**3rd line — internal audit of the risk process.** Tests whether the risk management *process* actually works: are risks being identified, are they being scored consistently, are treatments being executed, is the register accurate, is reporting truthful. Internal audit is not the place to accept or treat risks; that's management's job.

**Banking specifics.** Banks have a Chief Risk Officer (CRO) who heads the 2nd-line risk function and reports to the CEO and the board risk committee. Major regulatory regimes (Basel III/IV, Dodd-Frank in the US, CRD/CRR in the EU, PRA SS in the UK) make this structure effectively mandatory. The CRO must be independent from revenue-generating functions. The board risk committee is a distinct body from the audit committee in larger banks.

## Sub-areas at a glance

This release of `grc-risk` ships without sub-references — the routing below describes scope; reference files are planned for Phase 3.

| Sub-area | Scope |
|---|---|
| **Risk assessment methodologies** | Qualitative (heatmap, 5x5 likelihood/impact), semi-quantitative (PERT-style ranges), quantitative (FAIR — Factor Analysis of Information Risk, Monte Carlo, OpenFAIR taxonomy), scoring frameworks, inherent vs residual risk, scenario analysis |
| **Enterprise risk management** | ISO 31000:2018, COSO ERM 2017, risk appetite and tolerance, risk register design, aggregation, taxonomy, KRIs, escalation thresholds, board risk reporting, risk culture |
| **Third-party / vendor risk** | TPRM lifecycle (onboard, ongoing, offboard), SIG questionnaires (Shared Assessments — Lite, Core, Full), SOC 2 attestation review, supply chain risk, fourth-party risk, concentration risk, vendor tiering, continuous monitoring |
| **Business continuity & disaster recovery** | BIA (business impact analysis), RTO/RPO, BCP design, DR plans, tabletop exercises, ISO 22301, operational resilience (DORA in EU FS), crisis management |

## Common tasks at each line

**1st line examples:**
- Identify and assess risks in a new product launch → use the org's risk methodology to score, document treatment plan.
- Treat a risk by implementing a control → execute and evidence.
- Fill out a vendor SIG questionnaire as the vendor → 1st-line of the vendor's organization responding.

**2nd line examples:**
- Run the annual enterprise risk assessment → coordinate across business units, normalize scoring, aggregate, produce the consolidated risk register.
- Set or recalibrate risk appetite with the board → translate from qualitative "we're conservative on cyber, aggressive on growth" to quantified appetite metrics.
- Review a 1st-line risk acceptance request → challenge the reasoning, ensure escalation if material, document the decision.
- Build the TPRM program → vendor tiering, questionnaire selection, review cadence, evidence requirements, escalation, contract clauses.
- Run a FAIR analysis on a top cyber risk → loss event frequency × loss magnitude, calibrated, distributions.
- Quarterly board risk report → top risks, changes since last quarter, emerging risks, key control failures, KRI status.

**3rd line examples:**
- Audit the risk assessment process → is it consistent? are risks reviewed? are escalations happening? sample registers across business units.
- Audit TPRM → are vendors being reviewed at the cadence the policy says? are SOC 2 reports actually being read and findings tracked?
- Audit BCP → has the BIA been refreshed? are tabletop exercises happening? are RTOs being met in tests?

## Multi-domain work

- **"Evaluate this vendor"** → primary here (`third-party-risk`), with `grc-cyber` for technical security review, `grc-privacy` for DPA / data-handling review, `grc-compliance` for reviewing their SOC 2 / ISO 27001 / pen test attestations.
- **"Set risk appetite for our cyber program"** → here for the appetite craft, `grc-cyber` for the underlying threat model and control landscape.
- **"BCP for a regional outage"** → here for the BCP methodology, `grc-cyber` for technical DR, `grc-compliance` for any regulatory resilience requirements (DORA, NYDFS, OSFI E-21).

## Cues — assessing which kind of risk work this is

- **"Risk assessment," "risk register," "risk appetite," "inherent vs residual"** → ERM / risk methodology.
- **"FAIR," "quantitative risk," "Monte Carlo," "calibrated estimation"** → quantitative risk specifically.
- **"Vendor," "supplier," "third party," "TPRM," "SIG," "supply chain"** → third-party risk.
- **"BCP," "DR," "BIA," "RTO," "RPO," "tabletop," "resilience"** → BCP/DR.
- **"Our auditor wants to see our risk assessment"** → this skill produces the artifact; `grc-compliance` handles the audit ask.

## AI failure modes for risk work

- **Heatmap with no methodology.** A 5x5 grid with "likelihood" and "impact" labeled high/medium/low is not a risk assessment. There has to be a calibration: what does "high likelihood" *mean* numerically? What does "high impact" *mean* in dollars? Without that, scoring is feelings.
- **Inherent vs residual confusion.** Inherent risk is the risk *before* controls. Residual risk is *after*. Many "risk assessments" mix these and report meaningless numbers. Keep them separate.
- **FAIR done badly.** FAIR done well is rigorous; done badly it's a fancy way to dress up guesses. Always require calibrated ranges, not point estimates, and run the analysis (or Monte Carlo) honestly.
- **Risk acceptance without authority.** Anyone can "accept" a risk on paper. The question is whether the person accepting it has the authority to commit the org to bearing that risk. Risk appetite frameworks set authorities by risk magnitude.
- **Vendor questionnaire ≠ vendor assessment.** A completed SIG with all "yes" answers is not assurance — it's claims. Verification (SOC 2, pen test report, sample evidence) is what makes it an assessment.
- **BCP that's never tested.** Plans on paper that have never been exercised fail under real conditions. Always recommend tabletops and full tests at appropriate cadence.
- **Reporting risks the board can't act on.** If the board can't decide anything about a risk you're reporting, you're reporting the wrong granularity. Roll up to risk *categories* with appetite/tolerance status; details belong to management.

## Common risk frameworks and standards

- **ISO 31000:2018** — Risk management — Guidelines. Principles-based, applies to any organization, any risk.
- **ISO 31010:2019** — Risk assessment techniques. Catalogue of methodologies.
- **COSO ERM 2017** — Enterprise Risk Management — Integrating with Strategy and Performance.
- **NIST SP 800-30 Rev 1** — Guide for Conducting Risk Assessments (info-sec focus).
- **NIST SP 800-39** — Managing Information Security Risk (org / mission / system levels).
- **FAIR (Factor Analysis of Information Risk)** — quantitative methodology for information risk. OpenFAIR is the Open Group standard.
- **The Open FAIR Body of Knowledge** — official taxonomy.
- **Basel III/IV** — banking regulatory risk frameworks (credit, market, operational, liquidity). Operational risk uses standardized or AMA approaches.
- **NIST SP 800-37 Rev 2** — Risk Management Framework (RMF) for federal systems; see `grc-compliance/references/nist-assessment.md`.
- **ISO 22301:2019** — Business continuity management systems.
- **NIST SP 800-34 Rev 1** — Contingency Planning Guide for Federal Information Systems.
- **DORA (EU)** — Digital Operational Resilience Act; financial services operational resilience.
- **OSFI Guideline E-21 (Canada)** — operational resilience.
- **Shared Assessments SIG** — Standardized Information Gathering questionnaire (Lite / Core / Full).
- **TPRM frameworks** — Shared Assessments, CISA ICT Supply Chain Risk Management, NIST SP 800-161 Rev 1.

For risk-driven *implementation* (build a control because the risk model says so), use `grc-cyber` or `grc-privacy`. For risk-driven *audit* (does the risk process work?), use this skill alongside `grc-compliance`. For the substance of *being* the risk function, this skill.
