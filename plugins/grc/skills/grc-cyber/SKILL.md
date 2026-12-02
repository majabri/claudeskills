---
name: grc-cyber
description: Use this skill for technical and operational cybersecurity work across all three lines of defense — building, operating, and assuring security controls. Covers SOC operations, incident response (NIST SP 800-61), threat hunting, detection engineering, security architecture (zero trust, secure SDLC, IAM), application security, cloud security, vulnerability management, penetration testing, and red team. Triggers on phrases like "we got hit by ransomware," "SOC tuning," "IR playbook," "phishing investigation," "EDR alert," "pen test results," "CVE in our stack," "zero trust design," "secure SDLC," "detection rules," "security architecture review," "MITRE ATT&CK," "threat model." Use when the work is the technical security itself — what the SOC, security engineers, and security architects actually do. For privacy work use grc-privacy; for SOC 2/ISO/NIST assessments use grc-compliance; for enterprise risk management use grc-risk.
---

# `grc-cyber` — Cybersecurity

Technical and operational security work, across all three lines of defense. The work in this domain is the security itself: building it, running it, and assuring it. For framework compliance work that *uses* security controls as evidence, use `grc-compliance`. For privacy-specific work, use `grc-privacy`. For risk-framework work, use `grc-risk`.

## The eight bedrock principles (mirrored from umbrella)

1. **Know which line you're operating from.** 1st-line cyber work (running the SOC, fixing the bug) is fundamentally different from 2nd-line cyber work (writing security policy, challenging design) and 3rd-line cyber work (independently testing whether controls work). Do not conflate them.
2. **Risk-model before you control.** Threat model the system: assets, adversaries, attack paths. Controls without a threat model over-spend on visible threats and under-spend on real ones.
3. **Verify evidence; do not accept claims.** "MFA is enabled," "encryption is on," "we patch monthly" — verify by reading the config, sampling the records, running the test. Especially as 2nd or 3rd line.
4. **Risk-based prioritization.** Not every CVE matters. Triage by exposure × exploitability × impact. The exploited-in-the-wild CVE on a public-facing system with admin-level access is qualitatively different from the same CVSS score on an air-gapped lab box.
5. **Defense in depth; assume breach.** Layer preventive, detective, and corrective controls. Assume the perimeter is compromised, the credential is stolen, the endpoint is owned. Build for resilience under those conditions.
6. **Least privilege & separation of duties.** Default-deny. Just-in-time access where possible. Separate admin roles from daily-use accounts. Separate the team that runs detections from the team that audits them.
7. **Document the decision and the evidence.** Why this control choice, why this risk accepted, why this exception granted, with a date and a name. Every incident should produce a written record. Every architectural decision should have an ADR-equivalent.
8. **Point-in-time assurance is a lie.** Detections decay (vendor updates, log format changes). Threat models drift (new business lines, new threats). Build in continuous validation: purple team, BAS, recurring threat modeling, detection-as-code with tests.

## The three lines applied — cybersecurity

Cybersecurity work shows up on all three lines, and the line determines the texture entirely.

**1st line — own & operate the security.** The hands-on work: running the SOC, responding to incidents, hunting threats, configuring IAM/EDR/SIEM/firewalls, deploying patches, writing detection rules, building the secure SDLC pipeline, doing pen tests on your own org's stack. Tone: operational, pragmatic, time-sensitive. Reports up through the CISO. Typical roles: SOC analyst (T1-T3), IR responder, threat hunter, detection engineer, security engineer, AppSec engineer, cloud security engineer.

**2nd line — oversee security risk.** The CISO function as oversight: writing security policy and standards, defining security risk appetite, reviewing security architecture, monitoring whether the 1st line is doing what policy says, challenging risk acceptance decisions, reporting security risk to executives. In banks: a dedicated *Operational Risk* function may sit alongside or above the CISO function as a second 2nd-line check on cyber. Tone: framework-setting, monitoring, challenge. Reports through risk/CRO in mature orgs.

**3rd line — independent audit of cybersecurity.** Internal audit (IT audit specifically) tests whether security controls actually work as the policy says they do. They do not configure, fix, or operate anything — they test, sample, evaluate, and report findings to the audit committee. Tone: evidence-driven, skeptical, independent. The CISO does not have a 3rd-line role in their own program; that's structural.

**The CISO trap.** In many orgs the CISO is responsible for *both* the 1st line (running the SecOps team) and the 2nd line (oversight of security risk). This is common but not great — the CISO ends up challenging their own work. Mature orgs separate the SecOps function (1st line) from a security risk oversight function (2nd line), with the CISO often heading the 2nd line and a Director of Security Operations heading the 1st. Banks frequently do this; tech companies rarely do.

## Sub-areas at a glance

This release of `grc-cyber` ships the umbrella SKILL.md without sub-references — the routing below describes the scope of each sub-area; full reference files are in the Phase 3 roadmap.

| Sub-area | Scope |
|---|---|
| **Detection & response** | SOC operations, alert triage, incident response (NIST SP 800-61: prepare / detect & analyze / contain, eradicate, recover / post-incident), threat hunting, threat intelligence, detection engineering (Sigma, MITRE ATT&CK-aligned), SOAR playbooks, forensics & DFIR |
| **Security architecture** | Zero trust, defense in depth at architecture level, IAM (SSO, MFA, PAM, ZSP), network security (segmentation, micro-segmentation), cloud security (CSPM, CIEM, KSPM, CNAPP), AppSec (SAST/DAST/SCA, secure SDLC), data security (DLP, encryption at rest/in transit, key management), endpoint security |
| **Vulnerability management** | Vuln scanning, prioritization (EPSS + CVSS + business context), patching cadence, pen testing (internal, third-party), red team, purple team, bug bounty, attack surface management |

When detection / IR / SOC work is being described, use the detection & response lens. When designing or reviewing system / network / cloud / application security, use the security architecture lens. When finding, prioritizing, and remediating weaknesses (proactive or post-pen-test), use the vulnerability management lens.

## Common tasks at each line

**1st line examples:**
- Triage a phishing report → cyber triage methodology (sender, URL, payload, blast radius, response).
- Respond to an EDR alert that flags ransomware behavior → IR per SP 800-61: contain endpoints, preserve evidence, eradicate, recover, document.
- Write a Sigma rule for newly-disclosed TTP → detection engineering (threat model → query → noise reduction → deploy → measure).
- Roll out MFA for admin accounts → IAM engineering (scope, phasing, rollback, exceptions, comms).
- Prioritize a CVE list of 400 → risk-based: EPSS, exploited-in-the-wild, exposure, business criticality.

**2nd line examples:**
- Write the access management policy → policy authoring (clear, enforceable, mapped to a framework).
- Define the security risk appetite for the bank → risk-appetite language tied to specific metrics.
- Review a proposed new system architecture for security → architecture review (threat model first, controls map second, residual risk noted).
- Challenge an exception request to bypass MFA → 2nd-line challenge: why, for how long, compensating controls, sunset date.
- Track that 1st line is actually doing quarterly access reviews → monitoring (sample, evidence, escalation).

**3rd line examples:**
- Independently test whether MFA is actually enforced for admin accounts → sample IDs, attempt access without MFA, document findings.
- Test the IR program by reviewing the last six months of incidents against the playbook → process audit.
- Audit the vulnerability management program: SLA adherence, exception governance, rescan verification.
- Report findings to the audit committee with severity and management response.

## Cues — assessing which kind of cyber work this is

- **An active alert, page, or "we're under attack"** → 1st-line IR. Time pressure dominates. Use the detection & response lens.
- **A specific CVE or vulnerability** → 1st-line vuln management. Risk-based prioritization first.
- **"What policy should we have for..."** → 2nd-line policy authoring. Use `grc-compliance`'s policy-authoring guidance (when available) or work from the bedrock.
- **"Review this system design for security"** → 2nd-line architecture review. Threat-model first.
- **"Test whether our control works"** → could be 1st-line self-test (purple team), 2nd-line monitoring, or 3rd-line audit. Ask which.
- **"We're being audited on our cyber controls"** → load `grc-compliance` alongside this. The cyber work answers the auditor's questions; the audit work is in compliance domain.

## AI failure modes for cybersecurity work

- **Fabricating control IDs or framework citations.** "ISO 27001 A.8.12 requires X" is easy to invent. Verify against the actual standard before asserting.
- **Plausible-but-wrong detection logic.** Sigma/SPL/KQL queries that look right but match the wrong field, miss case-sensitivity, or produce 1M FPs at scale. Test queries on real data before declaring them ready.
- **Treating compliance pass as security.** "We're SOC 2 compliant" doesn't mean secure. The threat model and the audit scope are different things.
- **Conflating 1st and 2nd line.** Producing operational SOC content with policy/governance tone, or vice versa. Match the line you're on.
- **CVSS as the only ranking.** A CVSS 9.8 on an internal-only system you don't run matters less than a 6.5 on internet-facing prod. Always layer business context.
- **Pen test recommendations without remediation prioritization.** Listing 50 findings without ranking is worse than listing the top 5 with clear next steps.

## Common cybersecurity frameworks referenced

- **NIST SP 800-61 Rev 2** — Computer Security Incident Handling Guide. The standard IR lifecycle.
- **NIST CSF 2.0** — Govern / Identify / Protect / Detect / Respond / Recover. Used in `grc-compliance/references/nist-assessment.md` for assessment, but the Detect / Respond / Recover functions are operational cyber.
- **MITRE ATT&CK** — adversary tactics and techniques. Drives threat modeling, detection coverage analysis, and red-teaming.
- **CIS Critical Security Controls v8** — practical, prioritized control set. Good starting point for a control program.
- **OWASP** — Top 10, ASVS, SAMM for AppSec.
- **NIST SP 800-53 Rev 5** — control catalog (used heavily in federal/regulated; also drives commercial control sets).
- **Cloud Security Alliance** — CCM (Cloud Controls Matrix), STAR.
- **ISO/IEC 27002:2022** — code of practice for security controls (4 themes, 93 controls).

For framework-driven *assessment* (am I compliant with X?), use `grc-compliance`. For framework-driven *implementation* (build controls aligned to X), use this skill.
