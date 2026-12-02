---
name: grc-privacy
description: Use this skill for privacy and data protection work across all three lines of defense — building, operating, and assuring privacy programs. Covers GDPR, CCPA/CPRA, HIPAA, and global privacy law; data subject rights (DSAR/SAR/access/deletion/portability); Data Protection Impact Assessments (DPIA/PIA); Records of Processing Activities (ROPA); data mapping; consent management; privacy by design; breach notification (72-hour clocks); cross-border data transfers (SCCs, adequacy); DPO/CPO function. Triggers on phrases like "GDPR question," "DSAR request," "privacy policy," "DPIA," "data subject," "right to be forgotten," "consent banner," "breach notification," "data transfer," "SCCs," "data mapping," "privacy review," "ROPA," "DPO," "CPRA." Use when the work is privacy-specific — distinct from generic security or compliance work, with its own frameworks and operational machinery. For security controls use grc-cyber; for audit/framework certification use grc-compliance.
---

# `grc-privacy` — Privacy

Privacy and data protection work, across all three lines of defense. Privacy overlaps with cyber (data security is a privacy control) and compliance (privacy laws are compliance regimes), but is distinct enough — its own role (DPO/CPO), frameworks (GDPR/CCPA/HIPAA), and operational machinery (DSARs, DPIAs, ROPA) — to warrant its own domain.

## The eight bedrock principles (mirrored from umbrella)

1. **Know which line you're operating from.** 1st-line privacy work (handling personal data, fulfilling a DSAR) is fundamentally different from 2nd-line privacy work (writing privacy policy, running DPIAs as oversight, challenging data practices) and 3rd-line privacy work (independently auditing privacy compliance).
2. **Risk-model before you control.** In privacy, the "threat model" is broader: not just adversaries, but lawful processing limits, data subject rights, regulatory scrutiny, and harm to individuals. Map the data, then the purposes, then the lawful bases, then the risks to individuals.
3. **Verify evidence; do not accept claims.** "We only use the data for this purpose" — verify with logs, code, contracts. Privacy is enforced through both technical and procedural controls, both of which need evidence.
4. **Risk-based prioritization.** A processing activity touching health data for millions is qualitatively different from an internal HR record for a handful of employees. DPIA when high risk; lighter-touch when not. Don't treat every processing activity identically.
5. **Defense in depth; assume breach.** Encrypt, minimize, pseudonymize, segregate. If a system is breached, what does the attacker get? Privacy controls limit the *blast radius* of any breach.
6. **Least privilege & separation of duties — applied to data.** Data minimization is the privacy version of least privilege: collect the minimum needed for the purpose; retain only as long as needed; access only by those with a need.
7. **Document the decision and the evidence.** Privacy regulators want to see the *reasoning*: ROPAs document what you process and why; DPIAs document the risk analysis and mitigations; consent records document the lawful basis; SCC frameworks document the legal basis for transfers. "We forgot to document" is not a defense.
8. **Point-in-time assurance is a lie.** Privacy notices drift from actual practice; data flows expand without ROPAs being updated; new vendors get added without SCCs. Build recurring data-mapping refreshes, DPIA refresh triggers (material change), and consent log audits.

## The three lines applied — privacy

**1st line — own & operate privacy in the business.** Teams that handle personal data day to day. The customer service team handling DSAR responses. The marketing team running consent capture. The product team building data flows. The HR team handling employee records. Tone: operational. Reports up through business/product leaders.

**2nd line — oversee privacy.** The privacy office or DPO function. Writes privacy policy and standards; runs the DPIA program (or reviews 1st-line-run DPIAs); maintains the ROPA; reviews new processing activities; monitors DSAR SLAs; manages regulator inquiries; trains the org; challenges 1st-line data practices. Under GDPR (Articles 37-39) the DPO has a specifically protected, independent role — cannot be told what conclusion to reach, reports directly to the highest management level. Tone: framework-setting, monitoring, challenge.

**3rd line — independent audit of privacy compliance.** Internal audit independently tests whether privacy controls match policy and law. Tests DSAR completion against logged requests. Samples ROPA accuracy. Reviews DPIAs for quality. Reports findings to the audit committee. Tone: evidence-driven, independent. The DPO is *not* the 3rd line — the DPO is 2nd line, independent of operations but not of management oversight.

**The DPO independence specifics.** GDPR Article 38 protects DPO independence: cannot be dismissed for doing the job, no conflict of interest with other roles, direct reporting to top management. In banking, the DPO is sometimes part of the broader Compliance function under a CCO; that's permitted as long as independence is preserved. The DPO/CPO is not equivalent to a 3rd-line auditor — they're a 2nd-line oversight function with elevated regulatory protection.

## Sub-areas at a glance

This release of `grc-privacy` ships without sub-references — the routing below describes scope; reference files are planned for Phase 3.

| Sub-area | Scope |
|---|---|
| **Privacy law** | GDPR (EU), UK GDPR, CCPA/CPRA (California), HIPAA (US health), LGPD (Brazil), PIPEDA (Canada), POPIA (South Africa), state laws (Virginia, Colorado, Connecticut, Utah, Texas, Oregon, others); requirements: lawful bases, consent standards, transparency, rights, transfers, retention, breach notification, DPO mandates |
| **Privacy operations** | DPIAs/PIAs, data subject rights handling (access, erasure, portability, rectification, restriction, objection), ROPA maintenance, data mapping, consent management (collection, withdrawal, record-keeping), privacy notices, breach notification operations, vendor data-processing agreements (DPAs), Standard Contractual Clauses (SCCs) and transfer impact assessments (TIAs), retention/deletion programs |

## Common tasks at each line

**1st line examples:**
- Handle an incoming GDPR DSAR (Article 15 access request) → 30-day clock, identity verification, data search, redaction, response.
- Implement consent banners on a new website → lawful basis selection, granular consent, withdrawal, logging.
- Onboard a new vendor that will process personal data → DPA, SCCs (if cross-border), security review with vendor risk.
- Run privacy-by-design review on a new feature in the product → data minimization, retention, purposes, lawful basis.

**2nd line examples:**
- Run a DPIA for a high-risk processing activity (e.g., automated decision-making in hiring) → identify risks to individuals, assess severity and likelihood, define mitigations, document residual risk and consultation outcomes.
- Maintain the ROPA → quarterly refresh, change triggers, completeness review.
- Write/update the public privacy notice → match to actual practice, lawful bases, retention, rights, contact, jurisdiction-specific addenda.
- Respond to a regulator inquiry (e.g., a DPA investigation) → coordinate with legal, gather evidence, draft response.

**3rd line examples:**
- Audit a sample of DSARs from the last quarter against the 30-day SLA and quality of response.
- Test the ROPA against discovered actual data flows (interviews + sample system queries).
- Audit consent records to verify they meet "freely given, specific, informed, unambiguous" (GDPR Art 7).
- Review the breach notification process: were past breaches notified to the right authorities within the right windows?

## Common privacy tasks routed across domains

- **"We had a data breach"** → starts in `grc-cyber` (IR) then immediately fires `grc-privacy` (notification clock). Under GDPR Article 33, 72 hours to notify supervisory authority. Under state laws, varies (60 days HIPAA, varies by state for general PII). Joint cyber + privacy + legal exercise.
- **"Vendor wants our data — what do we do?"** → privacy (DPA, SCCs, processor obligations under Art 28) + `grc-risk` (third-party risk assessment) + `grc-cyber` (technical security review).
- **"SOC 2 with Privacy TSC"** → primarily `grc-compliance` (run the audit) with `grc-privacy` driving the actual privacy controls being audited.

## Cues — assessing which kind of privacy work this is

- **"Data subject," "DSAR," "right to..."** → 1st-line operations, handling the rights request.
- **"Privacy policy," "privacy notice"** → could be drafting (2nd-line) or operating (1st-line). Distinguish.
- **"DPIA," "privacy impact assessment"** → 2nd-line oversight (or 1st-line preparing the inputs).
- **"Data mapping," "ROPA"** → 2nd-line maintenance, sometimes with 1st-line input.
- **"Audit our privacy program"** → 3rd-line. Do not mix with 1st/2nd line work.
- **"Are we GDPR compliant?"** → load `grc-compliance` for the audit/assurance angle and this skill for the privacy-specific substance.

## AI failure modes for privacy work

- **Mis-citing privacy law.** GDPR articles, state law sections, and HIPAA Safe Harbor specifics are easy to confuse. Verify against the actual statute or authoritative regulator guidance (e.g., EDPB, ICO, CNIL, CalAG).
- **Treating consent as a catch-all lawful basis.** Under GDPR there are six lawful bases (Art 6); consent is one and usually the weakest because it can be withdrawn. Often legitimate interests, contract, or legal obligation is the correct basis.
- **Confusing controller and processor obligations.** Most obligations attach to controllers; processors have a narrower set under Art 28. Get this right.
- **Suggesting "anonymization" loosely.** Truly anonymous data is out of GDPR scope; pseudonymized data is in scope. The threshold for true anonymization is high. Don't promise anonymization unless it really meets the standard.
- **Cross-border transfer hand-waving.** After Schrems II, EU-to-US transfers without SCCs+TIA (or adequacy via DPF) are risky. Don't say "just use SCCs" without acknowledging the TIA requirement.
- **Treating privacy as a US-vs-EU binary.** China's PIPL, Brazil's LGPD, India's DPDPA, UAE/KSA laws all have specific requirements. For global products, multi-jurisdiction is the default.

## Common privacy frameworks and laws referenced

- **GDPR / UK GDPR** — the foundational EU/UK regime. Lawful bases, rights, DPO mandates, breach notification, transfers, fines up to 4% of global turnover.
- **CCPA / CPRA** — California's law (CPRA amended CCPA effective 2023). Sale/share of personal info, right to know/delete/correct/opt-out, sensitive PI category.
- **HIPAA** — US health information (PHI). Privacy Rule, Security Rule, Breach Notification Rule. Covered entities and business associates.
- **State omnibus laws** — Virginia (VCDPA), Colorado (CPA), Connecticut (CTDPA), Utah (UCPA), Texas (TDPSA), Oregon (OCPA), and growing.
- **NIST Privacy Framework 1.1** — voluntary framework analogous to CSF for privacy.
- **ISO/IEC 27701** — privacy information management extension to 27001.
- **PCI DSS** — for cardholder data (overlaps with security; lives in `grc-compliance`).
- **Sectoral laws** — GLBA (financial), FERPA (education), COPPA (children's), TCPA (marketing communications).

For framework-driven privacy *audit* work, use `grc-compliance`. For privacy-specific substance, this skill.
