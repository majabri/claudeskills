---
name: grc-compliance
description: Use this skill for framework compliance and audit work across all three lines of defense. Holds playbooks for SOC 2 (Type 1 and Type 2), ISO 27001:2022, and NIST assessments (CSF 2.0, SP 800-53, RMF), plus general audit management. Covers readiness assessments, gap assessments, internal audits, certification audits, evidence collection, control testing, finding remediation, Statement of Applicability, Trust Services Criteria, observation periods, mock audits, and working with external auditors as the auditee. Triggers on phrases like "SOC 2 prep," "SOC 2 Type 2," "ISO 27001 certification," "NIST assessment," "CSF profile," "audit prep," "evidence collection," "gap assessment," "mock audit," "auditor questions," "control testing," "compliance roadmap," "control mapping," "SoA," "PCI DSS," "HITRUST," "FedRAMP." Use for any framework-driven compliance or audit work. For privacy compliance use grc-privacy; for technical security itself use grc-cyber.
---

# `grc-compliance` — Compliance & Audit

Framework compliance and audit work, across all three lines of defense. This domain is the canonical home for framework playbooks (SOC 2, ISO 27001, NIST assessments) and for the audit-management craft. When work is framework-driven or audit-driven, route here even if the underlying substance is cyber, privacy, or risk.

## Important scope caveat (read first)

This skill can run **readiness assessments, gap assessments, internal audits, control testing, evidence preparation, mock audits, and audit-engagement coordination**. That is most of the real work and most of where Claude can add value.

This skill **cannot** issue or grant the formal third-party certifications:

- **SOC 2 reports** are issued only by **AICPA-licensed CPA firms**. Claude can help prepare for an audit, run mock audits, gap-assess, and review evidence, but the SOC 2 *report* itself comes from a CPA firm.
- **ISO 27001 certification** is issued only by **accredited certification bodies** (e.g., BSI, DNV, Schellman, etc., accredited under IAF). Claude can help build the ISMS, run the Clause 9.2 internal audit, run pre-certification gap assessments, but certification itself requires the accredited body.
- **PCI DSS attestation (RoC)** above a certain merchant level requires a **Qualified Security Assessor (QSA)**.
- **HITRUST CSF certification** requires an authorized **HITRUST External Assessor**.
- **FedRAMP authorization** requires a **3PAO** (Third Party Assessment Organization).

**NIST CSF has no certifying body** — a full CSF profile assessment is genuinely end-to-end doable.

Always be clear with the user about this boundary. Pretending Claude can "do" the audit is the worst kind of audit theatre.

## The eight bedrock principles (mirrored from umbrella)

1. **Know which line you're operating from.** 1st-line compliance work (the business unit operating a control) is different from 2nd-line compliance work (the compliance function monitoring and evidencing) and 3rd-line work (internal audit independently testing). The same control gets touched by all three, in different ways.
2. **Risk-model before you control.** Even in framework-driven work, the framework is a means, not the end. The end is managing risk. A control set without a risk model under it is a checklist exercise.
3. **Verify evidence; do not accept claims.** Compliance work is *about* evidence. The 2nd line collects it; the 3rd line tests it; the external auditor samples it. Stated claims that aren't backed by evidence won't survive.
4. **Risk-based prioritization.** A material weakness in a critical control matters more than 50 cosmetic gaps in a SoA. Spend remediation effort proportional to risk.
5. **Defense in depth; assume breach.** Frameworks assume layered controls. Don't try to satisfy a framework with a single control bearing all the weight.
6. **Least privilege & separation of duties.** Both *operational* (the principle in the controls themselves: access management, change management) and *structural* (the 2nd line is independent of the operations it monitors; the 3rd line is independent of management). Auditors look for both.
7. **Document the decision and the evidence.** Compliance work is documentation work. Why was this control deemed in scope? Why was this exception accepted? Who approved? When? What was the operating effectiveness evidence? Date, name, approval, evidence.
8. **Point-in-time assurance is a lie.** A SOC 2 Type 1 reports on design at a point in time. A SOC 2 Type 2 reports on operating effectiveness over a period — typically 3-12 months. Neither is a guarantee for the next day. ISO 27001 has annual surveillance because of this; HITRUST has interim assessments. Build the program for continuous compliance, not just audit windows.

## The three lines applied — compliance

**1st line — operate the controls.** The business units, IT teams, and process owners actually doing the work that the framework requires. Running the change-management process, granting access, doing the quarterly access review, encrypting data, patching systems, training staff. They produce most of the evidence by doing their normal jobs.

**2nd line — own the compliance function.** Compliance team or GRC function. Owns the framework mapping, the SoA (for ISO 27001), the control narrative, the evidence-collection process, the policy library. Coordinates with the external auditor as the *auditee*. Monitors that 1st line is actually operating the controls. Tone: framework-centric, evidence-centric, calendar-driven (audits have dates).

**3rd line — internal audit testing.** Independent function that tests whether controls actually operate as documented. Distinct from the external auditor — internal audit reports to the audit committee and tests against management's own policy, not against the framework as such (though the two often overlap). 3rd line provides assurance *to the board*; the external auditor (or accredited certification body) provides assurance *to external stakeholders*.

**External auditor / certification body.** Not part of the three lines but consumes their outputs. SOC 2: CPA firm. ISO 27001: accredited certification body. PCI DSS: QSA. The 2nd line interacts with the external auditor day-to-day during the audit; the 3rd line may interact during walkthroughs.

## Reference playbooks

This release ships four reference files. Load the relevant one(s) for the specific framework or audit work.

| If the task is about... | Read |
|---|---|
| SOC 2 readiness, Type 1, Type 2, evidence over the observation period, mock audit, TSC scoping | `references/soc2.md` |
| ISO 27001:2022 ISMS, Annex A, Statement of Applicability, Clause 9.2 internal audit, certification path | `references/iso-27001.md` |
| NIST CSF 2.0 profile assessment, NIST SP 800-53 control families, RMF (SP 800-37), SP 800-53A assessment | `references/nist-assessment.md` |
| Running or being subject to an audit (any framework), evidence management, finding remediation, control testing methodology | `references/audit-management.md` |

When the request names a framework, load that framework's playbook first. When the request is generic ("audit prep," "compliance roadmap"), load `audit-management.md` first and the relevant framework second.

## Common tasks at each line

**1st line (control operators) examples:**
- "Auditor wants evidence we ran our quarterly access review last quarter" → pull from your ticketing/IAM system, format, hand to 2nd line.
- "We need to actually run change management properly so it passes audit" → 1st-line process improvement.

**2nd line (compliance function) examples:**
- "Map our existing controls to SOC 2 TSC" → control mapping; identify gaps.
- "Build the evidence collection plan for the upcoming SOC 2 Type 2" → which controls, what evidence, what cadence, where stored.
- "Write the SoA for ISO 27001" → assess each Annex A control, mark in/out, justify, link to controls.
- "Coordinate the external audit kickoff" → schedule, scope, walkthrough, evidence portal.
- "Remediate the 14 findings from last audit" → ownership, timeline, evidence, re-test.

**3rd line (internal audit) examples:**
- "Internal audit plan for next year" → risk-based audit universe, frequency, scope.
- "Test the change management control: sample 25 changes, walk each one, document deviations."
- "Issue the audit report to the audit committee with findings, severity, management response."
- "Follow-up on prior findings: are they actually closed?"

## Compound work routed across domains

- **"Get us SOC 2 Type 2 ready"** → this skill drives, with `grc-cyber` for technical controls in scope, `grc-risk` for the risk-assessment control (CC3.1), `grc-privacy` if Privacy TSC is in scope.
- **"Auditor asked about our incident response"** → answer via `grc-compliance` framing (the auditor wants evidence) with `grc-cyber` substance (the IR program itself).
- **"Our vendor's SOC 2 report — review it"** → primarily `grc-risk` (third-party risk) consuming a `grc-compliance` artifact. Load both.

## Cues — assessing which kind of compliance work this is

- **Named framework** (SOC 2, ISO 27001, NIST CSF, PCI, HITRUST, FedRAMP) → load the relevant playbook.
- **"Audit," "auditor," "evidence," "finding"** → `audit-management.md`.
- **"Gap assessment," "readiness," "mock audit"** → typically Type 1 / pre-cert work; load the framework playbook for the target framework.
- **"Control mapping," "control narrative," "SoA"** → 2nd-line documentation work; load the framework playbook.
- **"Test this control"** → could be 2nd-line monitoring or 3rd-line audit testing. Distinguish by line.

## AI failure modes for compliance work

- **Fabricating control IDs.** SOC 2 Common Criteria, ISO 27001 Annex A controls (the 2022 set has 93 controls renumbered from the 2013 set's 114), NIST SP 800-53 controls — easy to invent or misnumber. Verify against the actual standard.
- **Confusing TSC names.** SOC 2 has five Trust Services Criteria: Security (mandatory), Availability, Processing Integrity, Confidentiality, Privacy. "Compliance" is not a TSC. "Security" is.
- **Treating Type 1 and Type 2 as different scopes.** They're not — they're different *time treatments* of the same control set. Type 1 = design at a point in time; Type 2 = operating effectiveness over a period.
- **Promising certification or report issuance.** Claude can't issue them. Always disclose.
- **Generic "best practice" recommendations.** A control that's required in one framework may be irrelevant in another. Anchor to the specific framework in scope.
- **Citing old standards.** ISO 27001 has a 2013 version and a 2022 version (current). NIST CSF has 1.1 and 2.0 (current). PCI DSS has 3.2.1 and 4.0 (current; 4.0.1 latest as of release). Use the current version unless the user specifies legacy.

## Common compliance frameworks referenced

Frameworks Claude can usefully work with:

- **SOC 2** — Trust Services Criteria. CPA-firm issued. See `references/soc2.md`.
- **ISO/IEC 27001:2022** — ISMS. Accredited-body certified. See `references/iso-27001.md`.
- **ISO/IEC 27002:2022** — code of practice for the Annex A controls.
- **ISO/IEC 27017** — cloud security extension.
- **ISO/IEC 27018** — privacy in cloud.
- **ISO/IEC 27701** — privacy information management extension.
- **NIST CSF 2.0** — voluntary framework. No certifying body. See `references/nist-assessment.md`.
- **NIST SP 800-53 Rev 5** — control catalog. Used in federal (FedRAMP, FISMA) and adopted commercially.
- **NIST SP 800-171 Rev 3** — for CUI handling (DoD contractors → CMMC).
- **CMMC 2.0** — DoD cybersecurity maturity certification. Levels 1-3.
- **PCI DSS 4.0** (4.0.1 current) — cardholder data. QSA attestation.
- **HITRUST CSF v11** — healthcare-adjacent; integrates HIPAA, NIST, ISO. Authorized assessor certified.
- **FedRAMP** — cloud services for US federal. 3PAO-assessed. Low, Moderate, High baselines.
- **SOX (ITGCs)** — IT general controls supporting financial reporting. External audit.
- **HIPAA Security Rule** — health information security; lives at the border of compliance and privacy.
- **GLBA Safeguards Rule** — financial services.
- **NYDFS 23 NYCRR Part 500** — NY financial services regulator.
- **DORA** (EU) — Digital Operational Resilience Act, financial services, applicable Jan 2025.

For the deep playbooks on SOC 2, ISO 27001, and NIST, see the references in this skill.
