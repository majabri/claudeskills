# L2 — Privacy & Legal Operations

**Tier:** L2 — Day-to-Day Compliance Execution
**Skill:** privacy-legal
**Version:** 1.0 | May 2026

> Use this file when running privacy operations: handling user rights requests, responding to breaches, managing vendor compliance, and preparing for audits.

---

## Part 1: Data Subject Access Requests (DSARs)

### Response Timelines by Jurisdiction

| Jurisdiction    | Acknowledge       | Respond         | Extension                              |
|-----------------|-------------------|-----------------|----------------------------------------|
| GDPR (EU)       | As soon as possible | 30 calendar days | +60 days for complex (notify user)   |
| UK GDPR         | As soon as possible | 30 calendar days | +60 days for complex                 |
| CCPA (CA)       | 10 business days  | 45 calendar days | +45 days (notify within original window)|
| PIPEDA (CA)     | As soon as possible | 30 calendar days | Reasonable extension with notice     |
| UAE PDPL        | —                 | Act promptly     | No clear statutory timeline           |
| Colorado CPA    | —                 | 45 calendar days | +45 days with notice                  |
| Virginia VCDPA  | —                 | 45 calendar days | +45 days with notice                  |

Best practice: Target 30 days for all DSARs regardless of jurisdiction.

### Types of DSARs

| Right                          | GDPR   | CCPA | PIPEDA | Description                                     |
|--------------------------------|--------|------|--------|-------------------------------------------------|
| Access                         | Art.15 | YES  | YES    | Provide copy of all personal data held          |
| Rectification                  | Art.16 | YES  | YES    | Correct inaccurate or incomplete data           |
| Erasure (Right to be Forgotten)| Art.17 | YES  | YES    | Delete personal data (with exceptions)          |
| Restriction                    | Art.18 | NO   | NO     | Pause processing while dispute is resolved      |
| Portability                    | Art.20 | YES  | NO     | Export data in machine-readable format          |
| Object to Processing           | Art.21 | Opt-out | NO  | Stop processing for marketing / profiling       |
| Opt-out of Sale/Sharing        | N/A    | YES  | NO     | Honor within 15 days                            |
| Automated Decision Rights      | Art.22 | NO   | NO     | Object to AI/automated profiling decisions      |

### DSAR Response Workflow

STEP 1: INTAKE (Day 0)
- DSAR received via privacy@domain.com or web form
- Log in DSAR tracker (date received, type, requestor details)
- Send acknowledgment within 48 hours (or 10 business days for CCPA)
- Assign DSAR owner

STEP 2: IDENTITY VERIFICATION (Days 1-5)
- Verify requestor identity using data you already hold
  (email on file, last 4 of account number — do NOT ask for passport/ID unnecessarily)
- For CCPA: verify using 2-factor method for sensitive requests
- If unverifiable: inform requestor and document

STEP 3: DATA DISCOVERY (Days 5-20)
- Query all systems containing personal data:
  - Core database (user profiles, applications, activity)
  - Email platform (communication history)
  - Analytics (if user-level data retained)
  - CRM (sales/support interactions)
  - Backups (may be excluded if anonymized)
  - Third-party processors (request data from vendors if needed)
- Compile full data inventory for this user

STEP 4: REVIEW AND REDACTION (Days 20-25)
- Remove third-party personal data (other users' data in records)
- Remove legally privileged information
- Remove trade secrets (narrow circumstances)
- Apply lawful exemptions if applicable

STEP 5: RESPONSE DELIVERY (By Day 30)
- Provide data in structured, machine-readable format (JSON or CSV preferred)
- Include:
  - All categories of data held
  - Purposes for which it is processed
  - Recipients / third parties it is shared with
  - Retention periods
  - Rights available (correction, deletion, etc.)
- Deliver securely (password-protected file, secure portal — not email plaintext)

STEP 6: DOCUMENTATION (Day 30)
- Log response date and method
- Archive copy of response
- Note any exemptions applied and rationale
- Close DSAR in tracker

### DSAR Exemptions

| Situation                              | GDPR             | CCPA             | Notes                        |
|----------------------------------------|------------------|------------------|------------------------------|
| Manifestly unfounded/excessive requests| May charge/refuse| May refuse       | Must document reasoning       |
| Third-party personal data involved     | Redact           | Redact           | Protect others' privacy       |
| Legal professional privilege           | Exempt           | Exempt           | Legal advice communications   |
| Active law enforcement / legal hold    | May withhold     | May withhold     | Document the hold             |
| Trade secrets                          | Limited exemption| YES              | Narrow and documented         |

---

## Part 2: Breach Response

### What Constitutes a Notifiable Breach

A personal data breach is any security incident leading to:
- Unauthorized access to personal data
- Unauthorized disclosure of personal data
- Accidental loss or destruction of personal data
- Alteration of personal data without authorization

Not every breach is notifiable — assess the risk to individuals' rights and freedoms.

### Breach Risk Assessment Matrix

| Factor           | Low Risk                     | High Risk                                      |
|------------------|------------------------------|------------------------------------------------|
| Data type        | Non-sensitive (name only)    | Sensitive (health, financial, biometric)       |
| Volume           | Few records                  | Thousands of records                           |
| Recipients       | Unknown, likely internal     | Known malicious actor                          |
| Reversibility    | Data recoverable             | Data exfiltrated or permanently lost           |
| Impact           | Minimal inconvenience        | Identity theft, discrimination, financial loss |

If ANY high-risk factors are present: notify supervisory authority.
If high risk to individuals: also notify affected individuals.

### Breach Notification Timelines

| Jurisdiction  | Notify Authority                                    | Notify Individuals              | Key Notes                             |
|---------------|-----------------------------------------------------|---------------------------------|---------------------------------------|
| GDPR (EU)     | 72 hours from awareness                             | Without undue delay (if high risk)| Clock starts when you become aware  |
| UK GDPR       | 72 hours to ICO                                     | Without undue delay             | Notify ICO even with incomplete info  |
| CCPA (CA)     | Copy to AG if >500 CA residents                     | Most expedient time possible    | Title "Notice of Data Breach" required|
| PIPEDA (CA)   | Notify Privacy Commissioner if real risk of harm    | Same breach triggers both       | Log all breaches                      |
| UAE PDPL      | Promptly to UAE Data Office                         | If significant harm risk        | Exact timelines vague                 |
| Saudi PDPL    | Per SDAIA guidance                                  | Per SDAIA guidance              | Implementing regs pending             |

### Breach Response Playbook

PHASE 1: DETECT AND CONTAIN (Hour 0-4)
- Security team confirms breach is real
- Isolate affected systems
- Preserve evidence — do not delete logs
- Brief executive team and legal counsel immediately
- Activate incident response team

PHASE 2: ASSESS (Hour 4-24)
- Determine: what data was affected? How many individuals?
- Classify data sensitivity
- Identify likely cause
- Assess risk to individuals using risk matrix
- Determine notifiability
- Document everything in breach log

PHASE 3: NOTIFY (Hour 24-72)
- If notifiable: draft supervisory authority notification
  Required content (GDPR Art. 33):
  - Nature of the breach
  - Categories and approximate number of data subjects affected
  - Categories and approximate number of personal data records affected
  - DPO contact details
  - Likely consequences of the breach
  - Measures taken or proposed to address the breach
- Submit to supervisory authority before 72-hour mark
- If high risk to individuals: prepare individual notification
- Log notification time and confirmation

PHASE 4: REMEDIATE (Days 3-14)
- Patch vulnerability or fix misconfiguration
- Reset compromised credentials
- Notify affected users (if required) with clear guidance
- Engage forensics if needed
- Brief insurance provider if cyber insurance held

PHASE 5: POST-INCIDENT (Days 14-30)
- Root cause analysis
- Update security controls to prevent recurrence
- Update incident response playbook
- Complete breach log entry
- Regulatory follow-up if supervisory authority requests more info
- Consider credit monitoring for high-risk breaches

### Breach Log Template

| Field                     | Content                                           |
|---------------------------|---------------------------------------------------|
| Breach ID                 | Unique identifier                                 |
| Date/Time Discovered      | Exact timestamp                                   |
| Date/Time Notified        | If applicable                                     |
| Description               | What happened                                     |
| Data Categories Affected  | e.g., names, emails, health data                  |
| Number of Records         | Approximate count                                 |
| Number of Individuals     | Approximate count                                 |
| Risk Assessment           | Low / Medium / High                               |
| Notifiable?               | Yes / No + rationale                              |
| Authority Notified        | Name, date, reference number                      |
| Individuals Notified?     | Yes / No + method                                 |
| Remediation Actions       | List of steps taken                               |
| Status                    | Open / Closed                                     |

---

## Part 3: Subprocessor and Vendor Management

### Vendor Privacy Due Diligence

Before onboarding any vendor that processes personal data:

[ ] Does the vendor have a DPA available?
[ ] Does the vendor maintain SOC 2 Type 2 or ISO 27001?
[ ] Does the vendor publish a subprocessor list?
[ ] Does the vendor support SCCs for international transfers?
[ ] Is the vendor's data location known and acceptable?
[ ] Does the vendor have a documented breach notification process?
[ ] Does the vendor support DSAR assistance?

### Subprocessor Register

| Vendor         | Purpose              | Data Categories     | Location    | DPA Signed | SCC Required | Certification       |
|----------------|----------------------|---------------------|-------------|------------|--------------|---------------------|
| AWS            | Cloud hosting        | All user data       | US (EU region)| YES      | YES          | ISO 27001, SOC 2    |
| SendGrid       | Transactional email  | Email, name         | US          | YES        | YES          | SOC 2               |
| Stripe         | Payment processing   | Payment data        | US          | YES        | YES          | PCI DSS, SOC 2      |
| Google Analytics| Analytics           | Behavioral          | US          | YES        | YES          | ISO 27001           |
| Intercom       | Customer support     | Name, email, messages| US         | YES        | YES          | SOC 2               |

Rule: Publish this list in your privacy policy or on a dedicated trust/legal page.

---

## Part 4: Regulatory Audit Preparation

### What Regulators Look For

1. Record of Processing Activities (ROPA)
2. Privacy policy — current version and version history
3. Consent records — proof of lawful consent
4. DPA register — agreements with all processors
5. DSAR log — all requests received and response timelines
6. Breach log — all incidents, assessments, and notifications
7. DPIA documentation — for high-risk processing activities
8. Training records — staff privacy training evidence
9. Data transfer records — SCCs, adequacy assessments

### Audit Readiness Checklist

Documentation (can you produce it in 48 hours?):
[ ] ROPA is current and complete
[ ] Privacy policy is current and version-controlled
[ ] All DPAs are signed and filed centrally
[ ] SCC documentation for each international transfer
[ ] Consent records with audit trail
[ ] DSAR log (closed and open requests)
[ ] Breach log (all incidents, not just notifiable ones)
[ ] Any DPIA documents for high-risk processing
[ ] Privacy training records for all staff

Operations (can you demonstrate live compliance?):
[ ] CMP is functioning (test in incognito)
[ ] Non-essential cookies are blocked before consent
[ ] DSAR intake is functional (test: submit a DSAR to yourself)
[ ] Privacy email is actively monitored
[ ] Retention policies are being enforced

---

## Part 5: DSAR Tools and Automation

| Tool      | Capability                                      |
|-----------|-------------------------------------------------|
| OneTrust  | End-to-end DSAR workflow automation             |
| DataGrail | Automated data discovery + DSAR fulfillment     |
| Transcend | Privacy infrastructure + DSAR automation        |
| Ethyca    | Open-source privacy engineering platform        |
| Mine      | User-facing data rights platform                |

Minimum viable DSAR system (early-stage):
- Intake: Google Form or Typeform -> Zapier -> Airtable tracker
- Identity verification: Email confirmation + account login
- Data export: Manual DB query + export to CSV
- Response: Templated email with secure file link
- Logging: Airtable with date, type, status, response date

---

Next: See privacy-legal-l3-strategy.md for governance design, AI Act compliance, and long-term program planning.
