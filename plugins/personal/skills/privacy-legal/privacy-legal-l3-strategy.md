# L3 — Privacy & Legal Strategy

**Tier:** L3 — Governance, Emerging Law, and Long-Term Planning
**Skill:** privacy-legal
**Version:** 1.0 | May 2026

> Use this file when designing your privacy governance structure, planning for emerging regulations, managing AI compliance obligations, and making long-term strategic decisions about data.

---

## Part 1: Privacy Governance Structure

### Roles and Responsibilities

| Role                          | When Required                                              | Responsibilities                                                       |
|-------------------------------|------------------------------------------------------------|------------------------------------------------------------------------|
| Data Protection Officer (DPO) | GDPR: mandatory if large-scale processing of sensitive data | Monitor compliance, advise on DPIAs, cooperate with supervisory authorities |
| Privacy Officer / Privacy Lead| Recommended for all platforms                              | Own privacy program, maintain ROPA, review vendor DPAs, coordinate DSARs |
| Legal Counsel                 | Required for breach response, regulatory inquiries         | Interpret regulations, review policies, manage regulatory relationships |
| Security Lead / CISO          | Required for breach response, DPIA                         | Technical controls, encryption, access management, incident response    |
| Engineering Privacy Champion  | Best practice                                              | Embed privacy by design in development; review new features             |

### NIST Privacy Framework Mapping

| Function      | Description                                             | Career Platform Actions                                              |
|---------------|---------------------------------------------------------|----------------------------------------------------------------------|
| Identify-P    | Map data flows, inventory systems, assess ecosystem risk | Maintain ROPA, annual data inventory, map all subprocessors          |
| Govern-P      | Policies, risk strategy, awareness and training          | Privacy policy, DPA register, staff training, quarterly reviews      |
| Control-P     | Data processing procedures, data management              | Retention schedules, consent management, access controls             |
| Communicate-P | Transparency to users; internal privacy communications   | Privacy notices, consent banners, DSAR responses, staff briefings    |
| Protect-P     | Security controls for privacy events                     | Encryption, breach response, DPIA process                            |

### Privacy Review Cadence

| Frequency              | Activity                                                                            |
|------------------------|-------------------------------------------------------------------------------------|
| Every new feature      | Privacy impact assessment — does this feature collect new data?                     |
| Every new vendor       | Vendor privacy due diligence + DPA execution                                        |
| Monthly                | Review DSAR log, breach log, consent metrics                                        |
| Quarterly              | Regulatory watchlist review; policy currency check; SCC review                      |
| Annually               | Full ROPA review; staff training; DPA registry audit; penetration test; DPIA review |

### Data Protection Impact Assessments (DPIAs)

Required by GDPR (Article 35) before processing that is "likely to result in a high risk."

When a DPIA is required:
- Large-scale processing of sensitive data
- Systematic profiling with significant effects on individuals
- Automated decision-making with legal or similarly significant effects
- Processing involving vulnerable individuals (minors, job seekers)
- New technologies where privacy impact is uncertain
- ANY AI-driven matching, ranking, or screening on your career platform

DPIA Structure:

1. Description of the processing
   - What data, why, how, by whom, for how long

2. Necessity and proportionality assessment
   - Is this the minimum data needed?
   - Is there a less privacy-invasive alternative?

3. Risk identification
   - What could go wrong? (unauthorized access, discrimination, harm to individuals)
   - Likelihood and severity of each risk

4. Risk mitigation measures
   - Technical controls (encryption, pseudonymization)
   - Organizational controls (access limits, training)
   - Legal controls (DPAs, consent)

5. Residual risk assessment
   - After mitigations: is the remaining risk acceptable?
   - If not: consult supervisory authority before proceeding

6. Sign-off
   - DPO review and sign-off
   - Executive approval for high-risk deployments

---

## Part 2: EU AI Act — Career Platform Compliance

### Why Career Platforms Are High-Risk

The EU AI Act classifies AI systems used in employment decisions as high-risk AI systems under Annex III. Career platforms using AI for:
- Matching candidates to jobs
- Ranking or scoring applicants
- Evaluating skills or cultural fit
- Making decisions about who sees which job listings
- Assessing interview performance (video/audio analysis)
- Predicting retention, performance, or churn

...are using high-risk AI systems with mandatory compliance obligations.

### High-Risk AI Obligations (EU AI Act)

| Obligation              | Description                                                        | Practical Action                                            |
|-------------------------|--------------------------------------------------------------------|-------------------------------------------------------------|
| Risk Management System  | Ongoing identification, evaluation, and mitigation of AI risks     | Document AI risks; review after model updates               |
| Data Governance         | Training data must be relevant, representative, bias-checked       | Audit training data for demographic bias; document sources  |
| Technical Documentation | Detailed docs of system purpose, design, performance               | Maintain AI system card with version history                |
| Record-Keeping          | Automatic logs of AI operation for post-hoc review                 | Log all AI decisions (who was ranked, when, what score)     |
| Transparency to Users   | Users must know when AI is influencing decisions                   | Disclose in privacy policy and at point of use              |
| Human Oversight         | Cannot have fully automated hiring decisions                       | Build human review step into any AI-driven screening        |
| Accuracy and Robustness | System must perform as documented across demographics              | Regular bias testing and performance audits                 |
| Registration            | Register in EU AI Act database before deployment                   | Register high-risk systems before serving EU users          |

### Timeline (as of May 2026)

| Date           | Milestone                                                                       |
|----------------|---------------------------------------------------------------------------------|
| February 2025  | Prohibited AI practices banned (emotion recognition, biometric categorization)  |
| August 2025    | GPAI model obligations apply                                                    |
| August 2026    | High-risk AI systems (employment) fully subject to obligations                  |
| February 2027  | High-risk AI embedded in regulated products                                     |

You have until August 2026 to be compliant for EU employment AI. Begin now.

### Prohibited AI Practices (Effective February 2025)

The following are banned outright in the EU:
- Emotion recognition systems in workplaces or educational institutions
- Biometric categorization to infer race, political opinions, trade union membership, religious beliefs, sexual orientation, or health data
- Social scoring systems that evaluate individuals based on social behavior
- Subliminal manipulation through AI

---

## Part 3: US State Law — Strategic Approach

### The Fragmentation Problem

As of mid-2026, 20+ US states have passed comprehensive privacy laws. Managing them individually is not viable.

Strategic approach: Comply with the most rigorous, apply universally.

GDPR + CCPA/CPRA as your baseline covers the strictest requirements. Exceptions:
- Texas and Nebraska: No revenue/volume threshold — apply regardless of size
- Washington My Health My Data Act: Extremely strict health data rules
- Children's data: Maryland prohibits sale; California CAADCA applies to minors

### US Federal Privacy Law — Status (May 2026)

The US does not have a comprehensive federal privacy law. The American Privacy Rights Act (APRA) has been proposed but has not passed Congress. Monitor:
- APRA progress — if passed, would preempt many state laws
- FTC enforcement actions — FTC continues to enforce privacy under Section 5
- Sector-specific rules (health, financial, children) remain federal regardless

---

## Part 4: Middle East — Strategic Positioning

### UAE Data Localization Strategy

UAE PDPL requires sensitive data of UAE residents to be stored within the UAE without explicit approval for transfers.

Practical strategy:
- Use a cloud provider with UAE data center availability (AWS Bahrain, Azure UAE North)
- Segment UAE user data to region-locked storage
- Document transfer impact assessments for any UAE data leaving the region
- Appoint a local representative or engage a UAE-based DPO if processing UAE data at scale

### Saudi Arabia PDPL — Monitoring Protocol

Saudi Arabia's PDPL implementing regulations are still evolving (third public consultation April 2025).

Strategy:
- Do not store Saudi user data outside Saudi Arabia without explicit SDAIA approval
- Monitor SDAIA guidance at sdaia.gov.sa quarterly
- Build data residency capability before scaling Saudi operations
- Engage a Saudi legal counsel familiar with SDAIA regulatory practice

---

## Part 5: Emerging Regulations Watchlist (as of May 2026)

| Topic                          | Status                           | Impact                                               | Action                                          |
|--------------------------------|----------------------------------|------------------------------------------------------|-------------------------------------------------|
| EU Digital Omnibus             | Proposed (2025) — not yet law    | May ease GDPR cookie consent, extend breach window   | Monitor European Parliament proceedings          |
| EU AI Act enforcement          | August 2026 deadline             | High-risk AI obligations fully apply                 | Complete DPIA, human oversight, registration     |
| US Federal Privacy Law (APRA)  | Stalled in Congress              | Could preempt state patchwork                        | Monitor; build to APRA standards proactively     |
| Canada PIPEDA reform           | Budget 2025 proposes data mobility| Adds data portability similar to GDPR               | Prepare portable data export capability          |
| Saudi PDPL implementing regs   | Third consultation April 2025    | Operational details still TBD                        | Monitor SDAIA; maintain flexible architecture    |
| UAE enforcement ramp-up        | Enforcement began 2024           | DPO requirements, breach timelines becoming clearer  | Engage UAE counsel; implement DPO if at scale    |
| Children's privacy (US)        | Multiple state bills; COPPA 2.0  | Broader minor definitions, stricter consent          | Audit minor-accessible features                  |
| US AI regulation (state level) | Colorado, Illinois leading       | Automated decision-making rules for employment       | Monitor and align with EU AI Act approach        |

---

## Part 6: Privacy Program Maturity Model

| Level   | Characteristics                                                                                   |
|---------|---------------------------------------------------------------------------------------------------|
| Level 1 | Reactive — no privacy policy, no consent management, responding to incidents after the fact       |
| Level 2 | Compliant — privacy policy published, CMP deployed, DPAs signed, DSAR process exists             |
| Level 3 | Managed — ROPA maintained, breach log active, staff trained, vendor register current              |
| Level 4 | Proactive — DPIAs conducted for new features, privacy by design embedded in SDLC, AI governance  |
| Level 5 | Strategic — privacy as competitive differentiator, published trust center, SOC 2 Type 2          |

Target for a career platform: Level 3 at launch, Level 4 within 12 months, Level 5 as you scale.

### Trust Center — Strategic Asset

A trust center is increasingly expected by enterprise buyers. Typically includes:
- Privacy policy and cookie policy links
- Security overview (encryption, SOC 2, certifications)
- Subprocessor list
- DPA template (downloadable)
- Penetration test summary or security certifications
- Breach response commitment
- Data residency options
- Contact for privacy/security inquiries

Examples to reference: Stripe Trust Center, HubSpot Trust Center, Notion Security

---

## Part 7: Key Regulatory Contacts

| Authority | Jurisdiction  | URL                      | Relevant For                              |
|-----------|---------------|--------------------------|-------------------------------------------|
| ICO       | UK            | ico.org.uk               | UK GDPR, breach reporting                 |
| CNIL      | France        | cnil.fr                  | GDPR (French lead SA)                     |
| BfDI      | Germany       | bfdi.bund.de             | GDPR (German lead SA)                     |
| DPC       | Ireland       | dataprotection.ie        | GDPR (key for US tech with EU HQ)         |
| CPPA      | California    | cppa.ca.gov              | CCPA/CPRA                                 |
| OPC       | Canada        | priv.gc.ca               | PIPEDA                                    |
| CAI       | Quebec        | cai.gouv.qc.ca           | Quebec Law 25                             |
| UAE Data Office | UAE     | uaedataoffice.gov.ae     | UAE PDPL                                  |
| SDAIA     | Saudi Arabia  | sdaia.gov.sa             | Saudi PDPL                                |
| FTC       | US Federal    | ftc.gov                  | Section 5, children's privacy, COPPA      |

---

Return to: privacy-legal-SKILL.md for the full skill overview and cross-references.

This skill is actively maintained. Last substantive update: May 2026.
Next review trigger: EU AI Act August 2026 milestone, Saudi PDPL implementing regulations, US federal privacy law developments.
