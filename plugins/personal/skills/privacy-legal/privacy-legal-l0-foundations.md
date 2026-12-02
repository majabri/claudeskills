# L0 — Privacy & Legal Foundations

**Tier:** L0 — Foundational Knowledge
**Skill:** privacy-legal
**Version:** 1.0 | May 2026

> Use this file when you need to understand which laws apply to your platform, what they require at a high level, and what terms mean. This is the regulatory primer — the "why" before the "how."

---

## Part 1: Core Concepts

### What Is Personal Data?

Personal data is any information that identifies or can identify a living individual. This is deliberately broad.

- Direct identifiers: Name, email, phone number, government ID, IP address
- Indirect identifiers: Job title + employer + location (combined) = identifiable
- Sensitive data (higher protection): Race/ethnicity, health, sexual orientation, biometric data, religious beliefs, political opinions, criminal history, financial data, union membership
- Career-platform specifics: Salary expectations, assessment scores, video interviews, behavioral tracking data — all personal data

Key rule: When in doubt, treat it as personal data and apply protections.

---

### Core Privacy Principles (Universal Across Jurisdictions)

These seven principles appear in some form across GDPR, CCPA, PIPEDA, UAE PDPL, and Saudi PDPL:

1. Lawful Basis / Purpose — You must have a legal reason to process data
2. Data Minimization — Collect only what you actually need
3. Purpose Limitation — Only use data for the stated purpose it was collected
4. Storage Limitation — Don't keep data longer than necessary
5. Accuracy — Keep data up to date; correct errors promptly
6. Security — Protect data with appropriate technical and organizational controls
7. Accountability — Be able to demonstrate compliance, not just claim it

---

### Lawful Basis Taxonomy (GDPR Model — Most Rigorous)

GDPR requires one of six lawful bases for every processing activity:

| Lawful Basis         | When It Applies                                             | Career Platform Example                       |
|----------------------|-------------------------------------------------------------|-----------------------------------------------|
| Consent              | User gives freely given, specific, informed, unambiguous consent | Marketing emails, optional analytics     |
| Contract             | Processing is necessary to fulfill a contract with the user | Creating and maintaining a user account       |
| Legal Obligation     | Processing required by law                                  | Tax records, employment law compliance        |
| Vital Interests      | Necessary to protect someone's life                         | Rare emergency situations                     |
| Public Task          | Exercising official authority or public interest            | Government-run career programs                |
| Legitimate Interests | Necessary for your legitimate interests, balanced against user rights | Fraud prevention, basic analytics    |

CRITICAL: "We put it in our Terms of Service" is NOT a lawful basis.
CRITICAL: Consent must be freely given (no bundling with terms), specific (per purpose), informed (clearly explained), and unambiguous (active action — no pre-ticked boxes).

---

## Part 2: Jurisdiction Primers

### GDPR — European Union

What it is: The General Data Protection Regulation. In force since May 25, 2018.
Who it applies to: ANY organization processing personal data of EU residents. No revenue or size threshold.

Core requirements for career platforms:
- Document a lawful basis for every processing activity
- Maintain a Record of Processing Activities (ROPA)
- Provide a privacy notice at point of collection
- Obtain explicit consent for sensitive data and marketing
- Honor 8 data subject rights
- Appoint a DPO if processing at scale
- Execute DPAs with all vendors
- Use SCCs for data transfers outside EEA
- Report breaches within 72 hours
- Conduct DPIAs for high-risk processing

8 Data Subject Rights (GDPR Article 12-22):
1. Right to be informed (privacy notice)
2. Right of access (DSAR — respond in 30 days)
3. Right to rectification (correct inaccurate data)
4. Right to erasure ("right to be forgotten")
5. Right to restrict processing
6. Right to data portability (export in machine-readable format)
7. Right to object (especially to direct marketing)
8. Rights related to automated decision-making / profiling

Fines: Up to 20M EUR or 4% of global annual revenue, whichever is higher.

---

### UK GDPR — United Kingdom (Post-Brexit)

What it is: The UK's retained version of EU GDPR, in force since January 1, 2021.

Key differences from EU GDPR:
- Enforced by the ICO only — no one-stop shop with EU
- Non-UK organizations must appoint a UK representative separately from any EU representative
- UK sets its own adequacy decisions for third-country transfers
- Breach reporting still 72 hours, but to ICO

Key rule: If you serve both EU and UK users, you need to comply with BOTH EU GDPR and UK GDPR separately.

---

### CCPA / CPRA — California, USA

Who it applies to (one of these thresholds):
- Annual gross revenue > $25 million
- Buys, sells, or shares personal data of 100,000+ California consumers/households per year
- Derives 50%+ of revenue from selling/sharing California consumers' personal information

Core rights for California consumers:
- Right to know (what data is collected, used, shared)
- Right to delete
- Right to correct inaccurate information
- Right to opt out of sale or sharing of personal information
- Right to limit use of sensitive personal information
- Right to non-discrimination for exercising rights

DSAR timelines:
- Acknowledge request within 10 business days
- Respond within 45 calendar days (extendable 45 more days with notice)
- Opt-out requests must be honored within 15 business days

Children's data: CPRA triples fines for violations involving data of consumers under 16.
Fines: $2,500/unintentional violation; $7,500/intentional violation.

---

### PIPEDA — Canada (Federal)

Who it applies to: Private-sector organizations in commercial activities across Canada. Applies to SaaS companies serving Canadian users.

10 PIPEDA Principles:
1. Accountability (designate a privacy officer)
2. Identifying Purposes (state why you're collecting data)
3. Consent (meaningful, informed consent required)
4. Limiting Collection (only collect what's needed)
5. Limiting Use, Disclosure, and Retention
6. Accuracy
7. Safeguards
8. Openness (publish your privacy practices)
9. Individual Access (honor access requests)
10. Challenging Compliance (complaints mechanism)

Provincial variants (stricter):
- Quebec (Law 25): GDPR-like in rigor. Privacy impact assessments required.
- Alberta (PIPA): Similar to PIPEDA with some differences.
- British Columbia (PIPA BC): Similar scope and requirements.

---

### UAE Federal Personal Data Protection Law

What it is: UAE Federal Decree-Law No. 45 of 2021. Enforcement began 2024.
Who it applies to: Any entity processing personal data of UAE residents. Applies to both controllers AND processors directly.

Key requirements:
- Obtain consent or have legitimate basis for processing
- Appoint a DPO if processing sensitive data at scale
- Data localization: sensitive data must be stored in UAE in many cases
- Cross-border transfers require UAE Data Office approval
- Data subject rights: access, correction, deletion, restriction, objection
- Immediate breach reporting (timeline vague — guidance pending)

---

### Saudi Arabia Personal Data Protection Law (PDPL)

What it is: Royal Decree M/19. Enforced by SDAIA. In effect March 2024; implementing regulations still evolving.
Who it applies to: Any entity processing personal data of Saudi residents.

Key requirements:
- Explicit consent for processing
- Data localization: personal data of Saudi residents must remain in Saudi Arabia
- Data subject rights: access, correction, deletion
- Breach notification obligations (exact timelines TBD)

Fines: Up to SAR 5 million; up to SAR 10 million for repeated violations.

---

### Key US State Laws Summary

| State        | Law            | In Effect | Consumer Threshold | Notable Feature                      |
|--------------|----------------|-----------|--------------------|--------------------------------------|
| Virginia     | VCDPA          | Jan 2023  | 100K consumers     | Data Protection Assessments required |
| Colorado     | CPA            | Jul 2023  | 100K consumers     | DPAs required for sensitive data     |
| Connecticut  | CTDPA          | Jul 2023  | 100K consumers     | Strong children's data protections   |
| Utah         | UCPA           | Dec 2023  | 100K consumers     | No DPA requirement                   |
| Texas        | TDPSA          | Jul 2024  | All businesses*    | No revenue/volume threshold          |
| Montana      | MCDPA          | Oct 2024  | 50K consumers      |                                      |
| Oregon       | OCPA           | Jul 2024  | 100K consumers     | Strong data minimization rules       |
| Delaware     | DPDPA          | Jan 2025  | 35K consumers      | Very low threshold                   |
| New Hampshire| NH Privacy Act | Jan 2025  | 35K consumers      | Very low threshold                   |
| New Jersey   | NJDPA          | Jan 2025  | 100K consumers     |                                      |
| Nebraska     | NDPA           | Jan 2025  | All businesses*    | No revenue/volume threshold          |
| Maryland     | MODPA          | Oct 2025  | 35K consumers      | Prohibits sale of children's data    |

*Exemption for small businesses as defined by the US Small Business Administration.

---

## Part 3: EU AI Act — Career Platform Impact

The EU AI Act classifies AI systems used in employment decisions as HIGH RISK.

High-risk AI uses in employment:
- Recruitment and selection of candidates
- Targeted job advertising
- Candidate evaluation and screening
- Performance monitoring
- Promotion and termination decisions

Obligations for high-risk AI systems:
- Risk management system throughout AI lifecycle
- Data governance for training data
- Technical documentation
- Transparency to affected individuals
- Human oversight — no purely automated employment decisions
- Accuracy, robustness, and cybersecurity standards
- Registration in EU database

Timeline:
- February 2025: Prohibited AI practices banned
- August 2025: GPAI model obligations apply
- August 2026: High-risk AI rules for employment fully apply

Fines: Up to 30M EUR or 6% of global revenue.

---

## Part 4: Children's Data Rules

COPPA (US Federal): Applies to under-13. Requires verifiable parental consent.
GDPR Article 8 (EU): Age of consent varies by member state: 13-16. Default is 16.
CPRA (California): Triple fines for violations involving data of users under 16.
CAADCA (California): Online services likely accessed by minors must apply privacy-protective defaults.

Key rule for career platforms: If your platform might be accessed by users under 18, implement age verification or treat all users as potentially minor.

---

## Part 5: Quick Reference — Consent Requirements

| Jurisdiction | Consent Standard                                    | Pre-Ticked Boxes?    | Bundled Consent?  |
|--------------|-----------------------------------------------------|----------------------|-------------------|
| GDPR (EU)    | Freely given, specific, informed, unambiguous       | NOT valid            | NOT valid         |
| UK GDPR      | Same as GDPR                                        | NOT valid            | NOT valid         |
| CCPA (CA)    | Opt-out model except for sensitive data             | OK for non-sensitive | N/A               |
| PIPEDA (CA)  | Meaningful consent; implied for low-sensitivity     | Context-dependent    | Limited           |
| UAE PDPL     | Explicit consent required (GDPR-like)               | NOT valid            | NOT valid         |
| Saudi PDPL   | Explicit consent required                           | NOT valid            | NOT valid         |

---

## Glossary

| Term          | Definition                                                                   |
|---------------|------------------------------------------------------------------------------|
| Controller    | Entity that determines the purpose and means of processing personal data     |
| Processor     | Entity that processes data on behalf of a controller                         |
| Data Subject  | The individual whose personal data is being processed                        |
| DSAR          | Data Subject Access Request — a formal request to exercise privacy rights    |
| DPIA          | Data Protection Impact Assessment — risk assessment for high-risk processing |
| DPA           | Data Processing Agreement — contract between controller and processor        |
| SCCs          | Standard Contractual Clauses — EU-approved mechanism for international transfers |
| ROPA          | Record of Processing Activities — internal documentation of all processing   |
| DPO           | Data Protection Officer — designated privacy official                        |
| Lawful Basis  | The legal reason that justifies processing personal data                     |
| Sensitive Data| Higher-protection categories: health, biometric, racial/ethnic, political    |
| Profiling     | Automated processing to evaluate personal aspects of an individual           |

---

Next: See privacy-legal-l1-implementation.md for building privacy policies, DPAs, and consent systems.
