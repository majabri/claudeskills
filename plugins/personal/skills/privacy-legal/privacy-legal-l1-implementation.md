# L1 — Privacy & Legal Implementation

**Tier:** L1 — Building Compliant Systems
**Skill:** privacy-legal
**Version:** 1.0 | May 2026

> Use this file when building or upgrading your platform's privacy infrastructure. This is where understanding (L0) becomes systems, policies, and working controls.

---

## Part 1: Privacy Policy

### Required Elements by Jurisdiction

| Element                          | GDPR | UK GDPR | CCPA/CPRA | PIPEDA | UAE PDPL |
|----------------------------------|------|---------|-----------|--------|----------|
| Identity of controller/company   | YES  | YES     | YES       | YES    | YES      |
| Data categories collected        | YES  | YES     | YES       | YES    | YES      |
| Purpose of processing            | YES  | YES     | YES       | YES    | YES      |
| Lawful basis for each purpose    | YES  | YES     | NO        | Implied| YES      |
| Retention periods                | YES  | YES     | NO        | YES    | YES      |
| Third-party sharing details      | YES  | YES     | YES       | YES    | YES      |
| User rights and how to exercise  | YES  | YES     | YES       | YES    | YES      |
| Contact / DPO details            | YES  | YES     | YES       | YES    | YES      |
| International transfer info      | YES  | YES     | NO        | YES    | YES      |
| Cookie / tracking disclosure     | YES  | YES     | YES       | YES    | YES      |
| "Do Not Sell or Share" link (CA) | NO   | NO      | YES       | NO     | NO       |

### Privacy Policy Structure Template

1. Introduction and Company Identity
   - Who you are, how to contact you, DPO contact (if applicable)

2. What Personal Data We Collect
   - List categories (account data, profile data, usage data, communications, payments)
   - Note what is sensitive data

3. How We Collect Data
   - Directly from you (registration, forms)
   - Automatically (cookies, analytics, behavioral tracking)
   - From third parties (social login, background checks, partners)

4. Why We Process Your Data and Our Legal Basis (GDPR)
   - Per purpose: lawful basis, description, retention period

5. How We Share Your Data
   - Service providers / processors (with DPAs)
   - Business partners
   - Legal requirements
   - Corporate transactions (M&A)

6. International Data Transfers
   - Countries data may be transferred to
   - Transfer mechanisms (SCCs, adequacy decisions)

7. Data Retention
   - Per category retention periods
   - How to request deletion

8. Your Rights
   - List applicable rights by region
   - How to submit a request (email, form, both)
   - Response timeline commitments

9. Cookies and Tracking
   - What cookies you use and why
   - Link to Cookie Policy / CMP preference center

10. Children's Privacy
    - Age minimums
    - Parental consent process

11. Changes to This Policy
    - How you notify users of material changes

12. Contact and Complaints
    - Privacy contact email
    - Supervisory authority contact (for EU/UK users)

### Writing Tips

- Plain language: Write at a 7th-grade reading level.
- Be specific: Vague policies are red flags for regulators.
- Layered approach: Use a short summary at the top linking to detailed sections.
- Translate: If serving non-English markets, translate the full policy.

---

## Part 2: Consent Management

### Consent Architecture

Consent is not a single event — it is a system.

1. COLLECTION LAYER
   - Cookie consent banner (CMP)
   - Registration consent checkboxes
   - In-app consent prompts for new purposes

2. STORAGE LAYER
   - Consent database with timestamp, IP, consent version, specific purposes
   - Per-user consent record (audit trail)

3. ENFORCEMENT LAYER
   - Block non-essential scripts until consent granted
   - CRM integration: suppress marketing if no marketing consent
   - Analytics: anonymize if no analytics consent

4. MANAGEMENT LAYER
   - User preference center (update / withdraw consent at any time)
   - Consent version tracking (re-consent when policy changes materially)

### Cookie and Tracker Classification

| Category           | Description                                  | Consent Required? (GDPR)     |
|--------------------|----------------------------------------------|------------------------------|
| Strictly Necessary | Essential for basic functionality            | No consent needed            |
| Functional         | Remembers preferences (language, currency)   | Legitimate interest or consent|
| Analytics          | Measures usage (Google Analytics, Mixpanel)  | Consent required             |
| Marketing          | Tracks for advertising (Meta Pixel, LinkedIn)| Explicit consent required    |

Rule: All non-essential trackers must be blocked until the user actively consents.

### Consent Management Platform (CMP) — Selection Criteria

| Criterion              | What to Look For                                          |
|------------------------|-----------------------------------------------------------|
| Jurisdiction support   | GDPR, UK GDPR, CCPA, PIPEDA, UAE                          |
| Automatic cookie scan  | Auto-detects and classifies trackers                      |
| Consent logging        | Timestamped, auditable consent records                    |
| Google Consent Mode v2 | Required for Google Ads compliance in EU                  |
| IAB TCF 2.2            | Required if you work with ad tech partners                |
| Geolocation            | Shows different banners based on user location            |
| API/SDK                | Syncs consent signals to your backend, CRM, analytics     |
| Multi-language         | Automatic translation for global audiences                |

Notable CMPs: OneTrust, Cookiebot (Usercentrics), TrustArc, Termly, Osano

### Consent Record Schema

Every consent event should be stored with:

{
  "user_id": "uuid",
  "session_id": "uuid",
  "timestamp": "2026-05-02T14:00:00Z",
  "ip_address": "hashed",
  "user_agent": "string",
  "consent_version": "v2.3",
  "jurisdiction": "EU",
  "purposes": {
    "analytics": true,
    "marketing": false,
    "functional": true,
    "strictly_necessary": true
  },
  "method": "explicit_banner_click",
  "withdrawal_timestamp": null
}

---

## Part 3: Data Processing Agreements (DPAs)

### When a DPA Is Required

A DPA is required whenever you share personal data with a third-party processor:
- Cloud hosting (AWS, GCP, Azure)
- Email service providers (SendGrid, Mailgun)
- Analytics (Google Analytics, Mixpanel)
- CRM (HubSpot, Salesforce)
- Payment processors (Stripe)
- Background check providers
- AI/ML providers
- Video interview platforms

### GDPR Article 28 — Required DPA Elements

1. Subject matter, duration, nature, and purpose of processing
2. Type of personal data and categories of data subjects
3. Processor processes only on documented instructions from controller
4. Confidentiality — all authorized personnel bound to confidentiality
5. Security measures — appropriate technical and organizational measures
6. Subprocessor management — prior written consent; flow-down DPA required
7. Data subject rights — processor assists controller in responding to DSARs
8. Assistance with compliance — DPIAs, breach notification, security
9. Return or deletion of data at end of engagement
10. Audit rights — controller can audit processor compliance

### Subprocessor Flow-Down

Your Platform (Controller)
    -> DPA (Art. 28)
Email Provider (Processor)
    -> DPA (equivalent protection)
Email Provider's Cloud Provider (Subprocessor)

Action: Maintain a public subprocessor list. Notify users when you add new subprocessors. Give users 30 days to object before adding.

---

## Part 4: Privacy by Design

### The 7 Foundational Principles

1. Proactive, not reactive — prevent privacy issues before they occur
2. Privacy as the default — most protective settings are the default
3. Privacy embedded into design — not bolted on as an afterthought
4. Full functionality — privacy and functionality are not trade-offs
5. End-to-end security — protect data throughout its lifecycle
6. Visibility and transparency — be open about what you do
7. Respect for user privacy — keep it user-centric

### Privacy by Design Checklist for Career Platforms

Data Collection:
[ ] Does every field in your registration form have a documented purpose?
[ ] Are optional fields clearly marked?
[ ] Do you have a data map showing where each field is stored?
[ ] Are you collecting any data you don't actually use?

Data Storage:
[ ] Is personal data encrypted at rest (AES-256 or equivalent)?
[ ] Is data encrypted in transit (TLS 1.2+)?
[ ] Is sensitive data additionally protected?
[ ] Is production data isolated from development/staging environments?

Access Controls:
[ ] Is access to personal data role-based (least privilege)?
[ ] Are access logs maintained and reviewed?
[ ] Is MFA enforced for systems accessing personal data?
[ ] Are former employees' access revoked immediately on offboarding?

Retention:
[ ] Do you have a documented retention schedule per data category?
[ ] Is deletion automated or does it require manual action?
[ ] Are deleted records confirmed as deleted (including backups)?

### Data Retention Schedule — Career Platform Example

| Data Category                  | Retention Period              | Legal Basis         | Deletion Method        |
|--------------------------------|-------------------------------|---------------------|------------------------|
| Active user account            | Duration of account + 1 year  | Contract            | Automated deletion     |
| Closed account (no legal hold) | 30 days post-closure          | Legitimate interest | Automated deletion     |
| Job applications (rejected)    | 6 months                      | Legitimate interest | Automated deletion     |
| Job applications (hired)       | Duration of employment + 7 yrs| Legal obligation    | Manual with audit      |
| Payment records                | 7 years                       | Legal obligation    | Secure archive         |
| Consent records                | 5 years post-consent          | Legal obligation    | Secure archive         |
| Breach records                 | 5 years                       | Legal obligation    | Secure archive         |
| Analytics / behavioral data    | 13 months                     | Consent             | Automated anonymization|
| Marketing list (unsubscribed)  | 2 years (suppression list)    | Legitimate interest | Suppression, not deletion|

---

## Part 5: International Data Transfers

### Transfer Mechanisms from EU/UK to Other Countries

| Mechanism                      | Description                                      | When to Use                                      |
|--------------------------------|--------------------------------------------------|--------------------------------------------------|
| Adequacy Decision              | EU Commission deemed country's laws adequate     | UK, Switzerland, Japan, Canada (partially)       |
| Standard Contractual Clauses   | Pre-approved EU contract templates               | US, UAE, KSA, and most countries without adequacy|
| Binding Corporate Rules (BCRs) | Approved intra-group transfer rules              | Large multinationals only                        |
| Explicit Consent               | Individual gives specific consent to transfer    | Not recommended as primary mechanism             |
| Necessary for Contract         | Transfer necessary to fulfill contract with user | Narrow use cases only                            |

For US-based platforms handling EU data: SCCs are your primary mechanism. Sign them with AWS, GCP, Azure, analytics vendors, and any US-based subprocessor.

Transfer Impact Assessment (TIA): Required after Schrems II. Assess whether the destination country's laws undermine SCC protections. Document the assessment.

---

## Part 6: Implementation Checklist (Launch-Ready)

Legal Foundation:
[ ] Privacy policy published and accessible from every page footer
[ ] Cookie policy published
[ ] Terms of service reference privacy policy
[ ] DPA executed with all vendors processing personal data
[ ] SCCs in place for US/international cloud providers

Consent:
[ ] CMP deployed with geo-detection
[ ] Non-essential cookies/scripts blocked until consent
[ ] Consent records stored with timestamp, version, user ID
[ ] User preference center accessible from footer
[ ] Marketing opt-in separate from account creation

Data Infrastructure:
[ ] Data map / ROPA documented
[ ] Encryption at rest and in transit
[ ] RBAC implemented for personal data systems
[ ] Retention schedule documented and automated where possible
[ ] DSAR intake process (email or form) operational

Incident Response:
[ ] Breach response playbook documented
[ ] Supervisory authority contacts saved
[ ] Internal escalation path defined
[ ] Breach log initialized

Operations:
[ ] DSAR response workflow documented
[ ] Privacy email monitored (privacy@yourdomain.com)
[ ] Quarterly privacy review scheduled

---

Next: See privacy-legal-l2-operations.md for DSAR handling, breach response, and audit procedures.
