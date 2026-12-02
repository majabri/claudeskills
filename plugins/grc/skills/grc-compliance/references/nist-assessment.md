# NIST Assessments — Playbook

A practical playbook for **NIST Cybersecurity Framework (CSF) 2.0 profile assessments** and **NIST SP 800-53 / RMF / 800-53A control assessments**. NIST has no certifying body, so unlike SOC 2 and ISO 27001, a full NIST assessment is **genuinely end-to-end doable** — Claude (and this skill) can do all of it, including writing the final assessment report. The only external requirement is when NIST is used inside a regulated context (FedRAMP, CMMC, FISMA) — those add their own assessor requirements.

## Scope caveat (read first)

**For pure NIST CSF assessment and NIST SP 800-53 assessment:** no external assessor required. Claude can run readiness, gap, full profile assessment, control assessment, and produce reports.

**For NIST inside regulated regimes:**

- **FedRAMP** (cloud services for US federal) — requires a 3PAO (Third Party Assessment Organization) accredited by A2LA. Claude can do everything *up to and including* the package preparation; cannot sign off on the SAR (Security Assessment Report) on behalf of a 3PAO.
- **CMMC 2.0** (DoD contractors) — Level 2 requires a CMMC Third-Party Assessor Organization (C3PAO); Level 1 allows self-assessment. Claude can do everything *up to* the C3PAO assessment for Level 2.
- **FISMA** — federal agencies assess their own systems under RMF; ATO (Authority to Operate) is granted by the agency's Authorizing Official (AO).
- **StateRAMP** — state-level analog to FedRAMP.

Below, the body of this playbook applies primarily to NIST CSF and NIST SP 800-53 assessments outside those regulated regimes. Notes are added where regulated regimes differ.

## The NIST framework family — what's what

Get the relationship straight before doing anything:

- **NIST CSF 2.0** — *voluntary* cybersecurity framework. Outcome-oriented, organized around six Functions. Used for organizational profile assessment. Released **Feb 2024** (CSF 1.1 retired, but mappings preserved).
- **NIST SP 800-53 Rev 5** — *catalog of controls*. ~1,000 controls across 20 control families. Used in federal contexts (mandatory for FISMA/FedRAMP) and adopted widely in regulated commercial. **Rev 5.1.1** is the current revision as of release.
- **NIST SP 800-53A Rev 5** — *assessment procedures* for 800-53 controls. The "how do I test if this control is in place" companion. Each control gets DETERMINE-IF statements with examine / interview / test procedures.
- **NIST SP 800-37 Rev 2** — *Risk Management Framework (RMF)*. The 7-step process for managing system-level cybersecurity and privacy risk in federal systems. Used in FISMA, FedRAMP.
- **NIST SP 800-171 Rev 3** — controls for protecting Controlled Unclassified Information (CUI) in non-federal systems. Subset/derivation of 800-53. The basis of CMMC.
- **NIST SP 800-30 Rev 1** — Guide for conducting risk assessments.
- **NIST SP 800-39** — managing information security risk at org / mission / system levels.
- **NIST SP 800-61 Rev 2** — incident handling guide (used in `grc-cyber`).
- **NIST AI RMF 1.0** — voluntary framework for AI risk management (Jan 2023).
- **NIST Privacy Framework 1.1** — voluntary, structured similarly to CSF.

In practice: **CSF for posture/profile assessment**, **800-53 + 800-53A for control assessment**, **RMF for managing federal systems through their lifecycle**.

---

## Part 1: CSF 2.0 profile assessment

The most common NIST assessment for non-federal orgs. Outputs a **Current Profile** (where you are) and a **Target Profile** (where you want to be), with a gap analysis.

### CSF 2.0 structure — get this right

**Six Functions:**

- **GOVERN (GV)** — the new function added in 2.0 (was previously embedded in Identify). Cybersecurity risk management strategy, expectations, policy.
- **IDENTIFY (ID)** — assets, business environment, governance (legacy), risk assessment, risk management strategy, supply chain risk.
- **PROTECT (PR)** — identity management, access control, awareness, data security, info protection, maintenance, protective technology.
- **DETECT (DE)** — anomalies and events, continuous monitoring, detection processes.
- **RESPOND (RS)** — response planning, communications, analysis, mitigation, improvements.
- **RECOVER (RC)** — recovery planning, improvements, communications.

GOVERN is at the center; the other five wheel around it.

**Each Function → Categories → Subcategories.** A Subcategory is the leaf-level outcome (e.g., GV.OC-01, ID.AM-01). There are ~106 Subcategories across the six Functions.

**Tiers (1-4)** characterize the *rigor* of the program — not maturity of a control. From Partial (1) to Adaptive (4). Tiers are applied to the Profile as a whole, not control-by-control.

**Profiles** are descriptions of the current and/or target cybersecurity posture. The assessment compares.

### Running a CSF 2.0 profile assessment

1. **Define scope.** What part of the organization (whole org, business unit, system) is being profiled.
2. **Choose information sources.** Existing policies, control inventories, prior audits, interviews with subject matter experts, vendor reports.
3. **Walk each Subcategory.** For each, characterize the current state: implemented / partially implemented / not implemented; with evidence. Capture maturity comments.
4. **Score the Current Profile.** Often per Subcategory with a 1-5 maturity score (1 = not implemented, 5 = optimized). Alternative: CMMI-style levels. There's no NIST-prescribed scoring; pick one and stick with it.
5. **Determine the Tier** — what overall rigor characterizes the program.
6. **Define the Target Profile.** Where does the org need to be, given its risk appetite, regulatory requirements, threat landscape. Often anchored to a target Tier and to specific Subcategory scores.
7. **Gap analysis.** Subcategory by Subcategory, current vs target.
8. **Prioritize.** Group gaps by impact, effort, dependency. Build a roadmap.
9. **Report.** Profile assessment report: scope, methodology, current profile, target profile, gaps, recommendations, roadmap.

### What a good CSF assessment looks like

- **Evidence-based.** Each Subcategory score is backed by something: a policy, a config, an interview note, a sample.
- **Risk-weighted.** Gaps aren't all equal; weight by Subcategories aligned to top risks (Identify → Risk Assessment outputs).
- **Tier-coherent.** Don't claim Tier 3 (Repeatable) when half the program is ad-hoc.
- **Honest about not-applicable.** Some Subcategories may not apply at scope. Mark and justify.
- **Roadmap is real.** Quarter-by-quarter, owned, with effort estimates.

### Common CSF assessment failure modes

- Self-scoring without evidence (Subcategory ticked "implemented" because somebody thinks it is).
- "Implemented" without distinguishing design vs operating effectiveness — CSF doesn't enforce this distinction, but a real assessment should.
- Treating Tiers as maturity levels for the whole org and ignoring per-Subcategory variance.
- Skipping GOVERN because the org doesn't have explicit governance documents. GOVERN is the new center; assess it honestly.
- Reading the framework once a year and scoring; profile assessments should be informed by *operations* — incident records, IR drills, access review evidence — not just policy.

---

## Part 2: NIST SP 800-53 / 800-53A control assessment

When you need a *control-level* assessment (FISMA, FedRAMP, CMMC, or commercial alignment), use 800-53 (the controls) and 800-53A (how to assess them).

### 800-53 Rev 5 structure

**20 control families** (each family has a 2-letter ID):
AC (Access Control), AT (Awareness and Training), AU (Audit and Accountability), CA (Assessment, Authorization, and Monitoring), CM (Configuration Management), CP (Contingency Planning), IA (Identification and Authentication), IR (Incident Response), MA (Maintenance), MP (Media Protection), PE (Physical and Environmental Protection), PL (Planning), PM (Program Management), PS (Personnel Security), PT (PII Processing and Transparency — added in Rev 5), RA (Risk Assessment), SA (System and Services Acquisition), SC (System and Communications Protection), SI (System and Information Integrity), SR (Supply Chain Risk Management — added in Rev 5).

Each control has:
- A **base control** (e.g., AC-2 Account Management).
- **Control enhancements** (e.g., AC-2(1), AC-2(2)).
- **Control discussion** explaining intent.
- **Related controls** mapping.

**Baselines** in 800-53B: Low, Moderate, High impact. FedRAMP also has a separate baseline structure. Choose a baseline; tailor with documented justification.

### 800-53A Rev 5 — assessment procedures

For each 800-53 control, 800-53A provides:

- **Determine-If statements** — what you're testing.
- **Examine / Interview / Test** procedures — how. (E = look at artifacts; I = ask people; T = run the test.)
- **Potential assessment objects** — what to examine, who to interview, what to test.

This is the procedural backbone of a real 800-53 assessment.

### Running an 800-53 control assessment

1. **Define system boundary.** What system, what components, where the system stops.
2. **Choose / confirm the baseline.** Low / Moderate / High (or FedRAMP equivalents).
3. **Tailor.** Add overlays, justify exclusions/parameters/scoping decisions. Document.
4. **Develop the assessment plan** (SAP).
5. **Conduct the assessment.** For each control, run the E/I/T procedures. Capture evidence. Record determinations.
6. **Document findings.** Each non-compliance is a finding with severity (High / Moderate / Low) and risk impact.
7. **Develop the Security Assessment Report (SAR).** Summary, methodology, results, findings, recommendations.
8. **POA&M (Plan of Action and Milestones).** Each finding gets a remediation plan with owner, dates, milestones.
9. **(Federal/FedRAMP) Authorization decision.** AO reviews SAR + POA&M and grants/denies ATO.

### What "good" looks like in an 800-53 assessment

- **Every control has a determination** (Satisfied / Other Than Satisfied / Not Applicable) with rationale.
- **Evidence is named and traceable.** Each E/I/T procedure has artifacts.
- **Findings are actionable** with specific remediation guidance.
- **Risk impact is articulated** — not just "non-compliant" but "what does this miss expose."
- **POA&M is realistic** with dates the org can actually hit.

### Common 800-53 assessment failure modes

- Treating 800-53 as a checklist without engaging control intent. Two implementations can satisfy AC-2; pick the one that fits the system.
- Skipping inheritance — many controls are inherited from a cloud provider (FedRAMP-authorized CSP). Inheritance has to be documented.
- Confusing "Not Applicable" with "Not Implemented." NA needs scope justification; NI is a finding.
- Assessing in a vacuum without RMF context. Authorization is a decision; the SAR informs it but doesn't make it.

---

## Part 3: The Risk Management Framework (NIST SP 800-37 Rev 2)

RMF is the **7-step process** for federal systems. Commercial orgs sometimes use it for rigor. The 7 steps:

1. **Prepare** — org-level (governance, risk strategy, common controls) and system-level (mission, system characterization).
2. **Categorize** — FIPS 199 + 800-60 impact level (Low/Moderate/High for C-I-A).
3. **Select** — 800-53 controls per baseline + tailoring.
4. **Implement** — deploy the controls and document.
5. **Assess** — run the 800-53A procedures, produce SAR.
6. **Authorize** — AO makes the risk-based ATO decision, signs the authorization package.
7. **Monitor** — continuous monitoring; reassess as needed; renew authorization periodically.

The first six are the "before ATO" path; step 7 is ongoing. ATO is typically valid up to 3 years; continuous monitoring keeps it alive.

**The deliverable bundle for authorization (the "authorization package")** typically includes:
- System Security Plan (SSP)
- Risk Assessment (per 800-30)
- Privacy Impact Assessment (if applicable)
- Security Assessment Plan (SAP)
- Security Assessment Report (SAR)
- POA&M
- Contingency Plan
- Configuration Management Plan
- Authorization decision document (ATO letter)

## Mapping CSF ↔ 800-53 ↔ ISO 27001 ↔ SOC 2

NIST publishes mappings; rough thumbnail:

- **CSF Subcategory → 800-53 controls** — informative references in CSF point to specific 800-53 controls per Subcategory.
- **CSF ↔ ISO 27001** — informative references mapping; not exact, but close on most controls.
- **800-53 ↔ ISO 27001 Annex A** — well-documented mapping (e.g., AC-2 ↔ A.5.16, A.5.18).
- **SOC 2 TSC ↔ everything else** — TSC are abstract; companies do their own mapping.

When pursuing multiple frameworks, build a master control set, map once, and reuse evidence.

## When to use which NIST asset

| Question | Use |
|---|---|
| "How mature is our cyber program overall?" | CSF 2.0 profile assessment |
| "Are these specific controls in place?" | 800-53 + 800-53A |
| "We're a federal agency / FedRAMP / CMMC" | RMF (800-37) + 800-53 + 800-53A |
| "We need a risk assessment" | 800-30 |
| "We need an incident-handling plan" | 800-61 (in `grc-cyber`) |
| "We handle CUI for DoD" | 800-171 / CMMC |
| "We're building/deploying AI" | NIST AI RMF |

## Working with regulators / accreditors

- **FedRAMP** — for cloud providers serving US federal customers. 3PAO assessment, JAB or Agency authorization. Continuous monitoring is non-trivial.
- **CMMC** — DoD contractors. CMMC 2.0 has Levels 1, 2, 3. Level 2 (Advanced) requires C3PAO assessment for most contractors handling CUI; some self-assessment is allowed for limited cases. CMMC Final Rule effective Dec 2024; rollout phased through DoD contracts.
- **FISMA** — federal agency systems. Agency-internal authorization.
- **StateRAMP** — state government cloud; analogous to FedRAMP at state level.

For these, this skill can prepare everything *up to* the formal accredited-assessor step.

## Quick checklist — am I ready for a CSF 2.0 profile assessment?

- [ ] Scope defined (org, business unit, or system).
- [ ] Stakeholders identified (info sources, interview subjects).
- [ ] Existing policies, control inventory, prior audits collected.
- [ ] Scoring methodology agreed.
- [ ] Tier interpretation agreed.
- [ ] Target Profile sketch (informed by business, risk, regulatory).
- [ ] Time on calendar (typical assessment is 4-12 weeks depending on scope).

## Quick checklist — am I ready for an 800-53 control assessment?

- [ ] System boundary documented (SSP started).
- [ ] FIPS 199 categorization done.
- [ ] Baseline chosen and tailored.
- [ ] Control implementations documented per family.
- [ ] Evidence accessible (configs, logs, policies, screenshots).
- [ ] Assessment plan (SAP) written.
- [ ] Stakeholders briefed; SMEs available for interview.

The deliverable from a NIST assessment is the report. The follow-on is the remediation roadmap. Both are within this skill's scope — Claude can write them.
