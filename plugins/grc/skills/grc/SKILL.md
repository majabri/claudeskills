---
name: grc
description: Use this skill as the entry point for any cybersecurity, privacy, compliance, or risk management work — whether running the SOC, responding to a data breach, writing a policy, conducting a SOC 2 / ISO 27001 / NIST assessment, building a privacy program, managing audits, or designing a risk framework. Triggers on phrases like "help with our security program," "we got breached," "SOC 2 audit prep," "GDPR DSAR," "risk assessment," "we need a policy," "vendor risk," "compliance gap," "privacy review," "control design," "CISO," "DPO," "internal audit," and on any compound task spanning multiple GRC domains (a breach is simultaneously cyber + privacy + compliance + risk). Applies the banking-style Three Lines model (1st line own/operate, 2nd line oversee/challenge, 3rd line independently assure) and routes to the right domain skill. Use even for casually-phrased requests where the underlying GRC work is substantial.
---

# GRC

The umbrella entry point for a four-domain Governance, Risk, and Compliance skill set covering **Cybersecurity, Privacy, Compliance, and Risk Management**. This skill holds the shared mental model (the Three Lines), the bedrock principles, and dispatches to the right domain based on the subject matter of the work.

> **Note on the name.** This skill is named `grc` because that's the industry-standard collective term for these four functions. The scope is broader than the literal acronym (Governance + Risk + Compliance) — it explicitly includes hands-on Cybersecurity and Privacy work alongside Compliance and Risk Management. If you're a future collaborator and the name throws you, the scope is what matters.

## What this skill is for

This is the place to start when GRC work comes in. It does four things:

1. **Teaches the Three Lines model** — the shared mental model that every GRC task is performed against. The single most important question to answer before any GRC work is: *which line am I on?*
2. **Holds the bedrock principles** — eight universal principles that apply across all four domains and all three lines. Canonical here; mirrored in each domain skill.
3. **Routes to the right domain** by helping identify whether the work is cyber, privacy, compliance, or risk — or some combination.
4. **Documents the system itself** — what's intentional, what's open to revision, how to extend it.

When a request clearly fires one domain (a specific SIEM alert → cyber; a GDPR DSAR → privacy; SOC 2 audit prep → compliance; risk register update → risk), the domain triggers directly and you don't need this umbrella. The umbrella matters most for (a) multi-domain work and (b) learning the Three Lines lens that everything else applies.

## The Three Lines model — the shared lens

The most important concept this skill teaches. Originally the **"Three Lines of Defense"** (3LoD), formalized in financial services and effectively mandatory for banks under regulatory regimes. The Institute of Internal Auditors (IIA) renamed and reframed it in **July 2020** as **"The Three Lines Model"** — principles-based, role-based, reframed around value creation rather than only defense. Banking still tends to run the stricter, more defensive classic version; this skill teaches the 2020 model with explicit callouts where regulated financial services apply it more rigidly.

**The model in one diagram:**

```
                Governing body / board / audit committee
                            ↓ oversight
    ┌──────────────────────┬───────────────────────┐
    │   1st line            │   2nd line             │   3rd line
    │   Own & operate       │   Oversee & challenge  │   Independently
    │                       │                        │   assure
    │   Operational mgmt    │   Risk, compliance,    │   Internal audit
    │   Process owners      │   security, privacy    │   (or equivalent)
    │   Business units      │   oversight functions  │
    └───────────────────────┴────────────────────────┴────────────────────
                            ← Reports to management →    Reports to board
                                                          (independent)
```

**1st line — own & manage risk.** Operational management and staff who own the risks their day-to-day activities create. They *design and operate the controls*. Examples: business unit leaders, IT operations, SOC analysts running playbooks, data-handling teams running DSARs, control owners. Tone: operational, hands-on. The orientation is *making the control work*.

**2nd line — oversee, support, challenge.** Risk, compliance, security, privacy oversight functions. They provide expertise, set frameworks and policy, monitor, and **challenge** the 1st line. They are independent of the operations they oversee but *not* independent of management overall. Examples: the CISO function, the DPO/privacy office, the compliance function, the ERM function. Tone: framework-setting, challenge, monitoring. The orientation is *is the control designed right, and is the 1st line actually doing it?*

**3rd line — independent assurance.** Internal audit (or an equivalent independent function). **Independent of management** — reports to the board / audit committee. Provides objective assurance on whether governance, risk management, and controls are working. **Cannot assure work it currently or recently performed** — that's the structural rule. Tone: evidence-driven, skeptical, independent. The orientation is *prove it works; I don't take your word for it.*

**External auditors and regulators** are sometimes informally called a "4th line." They are not part of the model proper but they consume its outputs.

### The single most important rule

**A function cannot independently assure its own work.** This is the structural principle that the entire model is built on. The team that designs a control cannot be the team that audits it. The CISO cannot be the head of internal audit. The privacy team that runs DPIAs cannot be the team that assures privacy compliance.

This is *structural* separation of duties — it's distinct from operational separation of duties (e.g., the person who initiates a payment can't also approve it). Both matter. Conflating lines is the defining structural failure of GRC programs.

### Why this matters before doing any work

The same task is done *completely differently* depending on which line you're on. Example: "review access controls."

| Line | What "review access controls" means |
|---|---|
| **1st line** | Configure and maintain the access control system; run the quarterly access review; remove leavers |
| **2nd line** | Set the access control policy; define the review cadence; monitor that 1st line actually does reviews; challenge findings |
| **3rd line** | Independently test whether access matches policy; sample evidence; report findings to the audit committee; do not fix anything yourself |

If you don't know which line you're on, you'll do the wrong job — or worse, you'll conflate them (e.g., the security team doing "internal audit" of its own controls and calling that assurance).

### Banking-flavor callouts

In regulated financial services, the model is applied more rigidly than the 2020 IIA version suggests. Expect:

- **Strict separation of reporting lines.** 2nd line risk and compliance functions report to a Chief Risk Officer (CRO) who reports to the CEO and the board risk committee, not under the CFO or COO. 3rd line internal audit reports to the audit committee, not the CEO.
- **Mandatory 2nd line presence.** Bank regulators (e.g., OCC, FRB, FDIC in the US; PRA/FCA in the UK; ECB in the EU) expect explicit, named, independent 2nd line risk and compliance functions for material risk categories.
- **Periodic regulator examinations** act as an additional external check on the 3rd line itself — a "5th line" of sorts.
- **The phrase "Three Lines of Defense" is still the working term** in banking even though IIA has officially moved on; use whichever term your audience uses.

If you're not in banking, you can flex on these points; if you are, don't.

## The eight bedrock principles

These apply across all four domains and all three lines. **The umbrella is the canonical source.** Each domain mirrors them inline so it works standalone, but if there's ever a discrepancy, this version wins.

1. **Know which line you're operating from.** Before doing the work, locate yourself: are you owning/operating the control (1st line), overseeing and challenging it (2nd line), or independently assuring it (3rd line)? It dictates your independence requirements, your tone, what "done" means, and who you answer to. Conflating lines — especially assuring your own work — is the defining structural failure of GRC.

2. **Risk-model before you control.** Before applying any control, name what you're protecting, what could go wrong, who the threat actors are, and the plausible paths. Controls without a risk model are guesses; they over-spend on visible threats and under-spend on real ones.

3. **Verify evidence; do not accept claims.** "It's encrypted," "we have backups," "the policy is followed" — get shown. Run the restore. Read the config. Sample the records. This is professional hygiene for the 1st line, the core job of the 2nd line (challenge), and absolute law for the 3rd line (assurance). Audit theatre dies on demand for evidence.

4. **Risk-based prioritization.** Triage by likelihood × impact in the context of the actual risk model. Not every CVE, finding, or gap is critical. "Everything is high" is corrosive — it hides what genuinely needs attention. Resources follow risk.

5. **Defense in depth; assume breach.** No single control is sufficient. Layer preventive, detective, and corrective controls so the failure of one isn't catastrophic. Design as if a credential, perimeter, vendor, or process has already failed — because in any realistic model, something has.

6. **Least privilege & separation of duties.** Default-deny; minimum access for the task; re-evaluate on role change. Separate execution from approval for high-impact actions. Separation of duties is also *structural* — it's the principle the Three Lines model is built on.

7. **Document the decision *and* the evidence.** Why was this risk accepted? Why this control chosen? Why this scope set? With a date and a name attached. The reasoning is the asset; future auditors, future responders, and future-you all need it. If it isn't written down, it didn't happen.

8. **Point-in-time assurance is a lie.** Compliance is the floor, not the ceiling — "we passed the audit" ≠ "we're secure / private / compliant / low-risk." And assurance decays: threats evolve, controls drift, people change roles and keep old access, vendors break your detections. Build in recurring testing and explicit refresh cadences. A snapshot of "we're fine" is not the same as being fine.

## Domain routing: which skill to load

Match the request to one (or more) and load the corresponding skill.

| Domain | Load when the request is about... |
|---|---|
| **Cybersecurity** (`grc-cyber`) | Technical security work: SOC operations, incident response, threat hunting, detection engineering, security architecture, IAM, vulnerability management, AppSec, cloud security, pen testing, red team |
| **Privacy** (`grc-privacy`) | Data protection: GDPR/CCPA/HIPAA, DSARs, DPIAs, ROPA, data mapping, consent, breach notification, cross-border transfers, DPO function |
| **Compliance** (`grc-compliance`) | Framework compliance and audit work: SOC 2 (Type 1 & 2), ISO 27001, NIST assessments (CSF 2.0, 800-53), PCI DSS, HITRUST, FedRAMP, audit management, evidence collection, control testing |
| **Risk Management** (`grc-risk`) | Risk-specific work: risk assessments, risk register, risk appetite, FAIR analysis, ERM, third-party/vendor risk, business continuity, DR planning |

### Multi-domain compound work

GRC work often spans domains. Load multiple in the order they apply:

- **"We had a data breach"** → cyber (incident response) → privacy (breach notification clock — 72hr GDPR, state laws) → compliance (regulatory reporting obligations) → risk (update register, lessons learned).
- **"Get us SOC 2 Type 2 ready"** → compliance (scope, framework, evidence) → cyber (technical controls in scope) → risk (risk assessment as a SOC 2 control) → privacy (if Privacy TSC is in scope).
- **"This vendor wants our SIG"** → risk (third-party risk is the primary frame) → compliance (controls they're asking about) → cyber + privacy (specific technical answers).
- **"Help us start a GRC program"** → all four, sequenced: risk (framework choice and risk appetite) → compliance (target framework: SOC 2/ISO/NIST) → cyber + privacy (operational implementation).
- **"We have a new regulation hitting us"** → compliance (scoping the requirement) → privacy (if data protection) → risk (residual risk after compliance) → cyber (technical implementation).

### Cues for assessing the domain

When the request doesn't obviously fire one domain, these cues help:

- **Words like "alert," "IR," "detection," "SOC," "vulnerability," "pen test," "EDR," "SIEM," "MITRE"** → cyber.
- **Words like "GDPR," "CCPA," "personal data," "DSAR," "consent," "DPIA," "DPO," "breach notification"** → privacy.
- **Words like "audit," "evidence," "SOC 2," "ISO 27001," "NIST," "control test," "framework," "SoA"** → compliance.
- **Words like "risk register," "risk appetite," "FAIR," "ERM," "vendor risk," "TPRM," "BCP," "BIA"** → risk.
- **"Policy," "control," "governance," "compliance"** alone are ambiguous — check what kind of policy/control/governance (security, privacy, framework, risk).
- **Multiple of the above in one request** → load multiple domains; start with the one that drives the timeline (incidents → cyber first; regulatory deadlines → compliance/privacy first).

If you genuinely can't tell, ask one clarifying question rather than guessing. But lean toward dispatching with the bedrock + Three Lines lens in hand even if the domain is uncertain — those alone cover most GRC hygiene.

## Dispatching examples

> **"Our SOC is missing too much. Help us tune."**
> → `grc-cyber`. 1st-line SOC operations work.

> **"A user wants their data deleted under GDPR."**
> → `grc-privacy`. 1st-line DSAR/erasure right.

> **"We need to be SOC 2 Type 2 by end of year."**
> → `grc-compliance` primary (load the `soc2.md` reference). Eventually pulls in `grc-cyber` for technical controls and `grc-risk` for the risk-assessment control.

> **"Build our vendor risk program."**
> → `grc-risk` primary (load `third-party-risk.md`). Pulls in `grc-compliance` for SOC 2 attestation review and `grc-cyber` for technical due diligence.

> **"Our auditor wants a Statement of Applicability."**
> → `grc-compliance` (load `iso-27001.md`). ISO 27001-specific.

> **"We got a ransomware hit."**
> → `grc-cyber` first (active IR). Then `grc-privacy` (data exfiltration → notification?), `grc-compliance` (regulatory reporting), `grc-risk` (post-incident).

> **"Internal audit found 14 gaps. Help us close them."**
> → Depends on the gaps. The umbrella's role here is to remind you which *line* you're on: if you're 1st-line remediating, that's domain work; if you're 2nd-line tracking remediation across the org, that's also domain work but with oversight tone; if you're 3rd-line, you don't remediate, you verify and re-test.

## Design notes — what's intentional, what's open to revision

**Intentional and load-bearing — change with care:**

- **Slicing by domain, not by altitude.** An earlier version (v0.1) sliced by altitude (L0 triage → L3 govern), mirroring `/devops`. That worked for software engineering because altitude is native to engineering work. For four-domain GRC scope, altitude was a stretch. The Three Lines model is *native* to risk, compliance, and privacy and generalizes cleanly to cyber. It absorbs most of what altitude was doing: 1st-line work spans triage→operate→build (old L0/L1/L2); 2nd-line work is policy/governance altitude (old L3-ish); 3rd-line independent assurance is a posture altitude didn't capture at all.
- **Four domains, not three.** Privacy could have been folded into Compliance. It wasn't, because privacy has matured into its own discipline with its own role (DPO/CPO), frameworks (GDPR/CCPA/HIPAA), and operational machinery (DSARs/DPIAs/ROPA) that don't reduce to generic compliance.
- **Domains are peers, not tiers.** Unlike `/devops`'s ordered L0→L3 tiers, the four domains are unordered. You route by subject matter, not escalation.
- **Three Lines model is canonical here, mirrored in domains.** Same discipline as the bedrock principles. If you change the model treatment, change it here first and propagate.
- **Compliance is the canonical home for framework playbooks.** SOC 2 lives in `grc-compliance` even though it touches cyber, risk, and (when in scope) privacy. Other domains cross-reference rather than duplicate. This avoids the four-domains-as-folder problem.

**Reasonable to revise:**

- The exact list of references in each domain. `grc-compliance` ships with `soc2.md`, `iso-27001.md`, `nist-assessment.md`, and `audit-management.md` (the explicit ask). Other domains have references planned but not all written in this version.
- The order in which compound-work examples sequence domains. The current sequencing reflects typical patterns; specific situations may differ.
- The relative depth of the four domain skills — cyber is the largest field by content volume but compliance carries the framework playbooks. Different orgs weight them differently.

**Open questions (genuinely uncertain):**

- **AI risk / AI governance as its own domain?** Currently rolled into `grc-risk` (governance) and `grc-compliance` (frameworks like NIST AI RMF, EU AI Act, ISO 42001). Could be a fifth domain if the work skews heavily there.
- **L4 for CISO / DPO / CRO / Chief Audit Executive strategy?** Currently rolled into each domain at the 2nd/3rd line level. Could be split out for executive-level work.
- **Red team / offensive security treatment.** Currently in `grc-cyber`. Could be its own thing.
- **Insurance and cyber-insurance work.** Currently distributed; not a strong fit anywhere.

## How to extend

Adding a new reference to a domain:
1. Create the reference file under the domain's `references/` directory.
2. Add a row to the domain's routing table in its `SKILL.md`.
3. Add a brief mention in the domain's "sub-areas at a glance" section.
4. Bump the version in the umbrella's changelog with what was added and why.

Adding a new domain:
1. Create a new skill directory `grc-<domain>/`.
2. Inline the bedrock principles (mirror from this umbrella).
3. Inline a domain-specific Three Lines applied section.
4. Add references as needed.
5. Update the routing table here.
6. Update cross-references in adjacent domains.

Modifying the bedrock or the Three Lines treatment:
1. Edit here first — this is the canonical source.
2. Propagate to each domain's inline copy.
3. Bump major version in the changelog.

Modifying a domain:
1. Edit the domain directly.
2. Note the change in the changelog here.

## AI failure modes umbrella-wide

When Claude is doing GRC work using these skills, three failure modes apply across all domains and lines:

- **Conflating lines.** Producing 3rd-line-flavored "assurance" output when actually doing 1st-line operational work, or vice versa. Counter by checking the line first, every time.
- **Citing controls that don't exist or mis-citing framework requirements.** SOC 2 / ISO 27001 / NIST control numbers and requirements look plausible but easy to fabricate. Counter by checking the actual framework text before stating a requirement; label inferences as inferences.
- **Pattern-matching to "best practice" without engaging the specific risk model.** Producing generic security/privacy/compliance advice that doesn't match the org's actual threats, data, scope, or risk appetite. Counter by asking — or naming — what the threat model and scope actually are before recommending controls.

All three are versions of skipping bedrock principles 1 (know your line), 2 (risk-model first), and 3 (verify evidence).

## Version

**1.0.0** (initial release — Phase 1 + 2)

### Changelog

- **1.0.0** — Initial release. Four domains (`grc-cyber`, `grc-privacy`, `grc-compliance`, `grc-risk`) plus this umbrella. Three Lines model and bedrock principles canonical here, mirrored in each domain. `grc-compliance` ships with framework playbooks: SOC 2 (Type 1 & 2), ISO 27001:2022, NIST assessments (CSF 2.0 / 800-53 / RMF), and audit management. Other domain references planned for Phase 3.
