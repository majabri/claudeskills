# GRC Skill Bundle — Install Guide

A four-domain GRC (Governance, Risk, and Compliance) skill set for Claude, with the banking-style **Three Lines model** as the connective tissue. Five skills total:

- **`grc`** — umbrella; teaches the Three Lines model, holds the 8 bedrock principles, routes to the right domain
- **`grc-cyber`** — cybersecurity work across all three lines
- **`grc-privacy`** — privacy and data protection
- **`grc-compliance`** — framework compliance + audit; ships with SOC 2, ISO 27001, NIST assessment, and audit-management playbooks
- **`grc-risk`** — enterprise and operational risk management

## Bundle contents

```
grc-bundle/
├── README.md                                   ← this file
├── grc/
│   └── SKILL.md
├── grc-cyber/
│   └── SKILL.md
├── grc-privacy/
│   └── SKILL.md
├── grc-compliance/
│   ├── SKILL.md
│   └── references/
│       ├── soc2.md
│       ├── iso-27001.md
│       ├── nist-assessment.md
│       └── audit-management.md
└── grc-risk/
    └── SKILL.md
```

10 files total (5 SKILL.md + 4 references + this README). All five skills have descriptions under the 1,024-character Claude.ai limit.

This is **Phase 1 + Phase 2** of the planned build: the five-skill spine plus the four compliance framework playbooks. Phase 3 (eight additional domain references for cyber, privacy, and risk) is on the roadmap; the domain `SKILL.md` files are usable standalone in the meantime.

## Install — Claude Code CLI

The Claude Code skills directory is at:

```
~/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin/<version>/skills/
```

(Exact `<version>` subdirectory varies by Claude Code release.)

To install, unzip the bundle and copy each skill folder into the skills directory:

```bash
# from the directory where you unzipped grc-skill-bundle.zip
SKILLS_DIR="$HOME/Library/Application Support/Claude/local-agent-mode-sessions/skills-plugin"
TARGET=$(find "$SKILLS_DIR" -type d -name "skills" -maxdepth 3 | head -n 1)
cp -R grc-bundle/grc "$TARGET/"
cp -R grc-bundle/grc-cyber "$TARGET/"
cp -R grc-bundle/grc-privacy "$TARGET/"
cp -R grc-bundle/grc-compliance "$TARGET/"
cp -R grc-bundle/grc-risk "$TARGET/"
```

Restart Claude Code. The skills should appear when invoked by their triggers (or visible via the skills inspector if available).

**Verification:** start a new Claude Code session and ask something like "help me think about our SOC 2 readiness" — `grc-compliance` should fire.

## Install — Claude.ai (web/desktop)

Claude.ai requires each skill to be **uploaded as its own zip** via the Settings UI. The bundle ships as one zip; you'll need to re-zip each subfolder individually:

```bash
cd grc-bundle
zip -r grc.zip grc
zip -r grc-cyber.zip grc-cyber
zip -r grc-privacy.zip grc-privacy
zip -r grc-compliance.zip grc-compliance     # this one includes references/
zip -r grc-risk.zip grc-risk
```

Then in Claude.ai:

1. Open **Settings** → **Capabilities** (or the equivalent section in your version of Claude.ai)
2. Find **Skills** (currently in beta; UI may vary)
3. **Upload skill** → choose `grc.zip` → confirm
4. Repeat for `grc-cyber.zip`, `grc-privacy.zip`, `grc-compliance.zip`, `grc-risk.zip`

Upload in any order, but `grc` (the umbrella) is the most important — it teaches the Three Lines model and routes to the others.

**Description length:** all five `SKILL.md` files have descriptions under the 1,024-character Claude.ai hard limit. If Claude.ai rejects an upload citing description length, something has been edited; check before re-uploading.

## Verification — what success looks like

Open a chat and try:

- *"What are the three lines of defense?"* → `grc` umbrella should fire and teach the model.
- *"We had a phishing incident — what now?"* → `grc-cyber` (detection & response).
- *"We need to be SOC 2 Type 2 ready by Q4."* → `grc-compliance` + the `soc2.md` reference.
- *"Help me run a NIST CSF profile assessment."* → `grc-compliance` + the `nist-assessment.md` reference.
- *"What's the GDPR clock on breach notification?"* → `grc-privacy`.
- *"Walk me through a vendor risk assessment for a new SaaS vendor."* → `grc-risk`.

## Architecture (one-paragraph version)

The five skills form a **matrix**: route by **domain** (the *what* — cyber / privacy / compliance / risk), and the work is **shaped** by which line of defense you're on (the *posture* — 1st line owns and operates the control, 2nd line oversees and challenges it, 3rd line independently assures it). The single most important rule, baked into bedrock principle #1, is: **know which line you're on before doing the work.** Every domain `SKILL.md` applies this same lens.

## Important scope caveat

The skill can run **readiness assessments, gap assessments, internal audits, control testing, evidence preparation, and mock audits** — that's most of the real work. It **cannot**:

- Issue a SOC 2 report (only AICPA-licensed CPA firms)
- Grant ISO 27001 certification (only accredited certification bodies)
- Sign as a PCI DSS QSA, HITRUST authorized assessor, FedRAMP 3PAO, or CMMC C3PAO

NIST CSF and SP 800-53 assessments outside the regulated regimes above can be done end-to-end — NIST has no certifying body. This caveat is built into the `grc-compliance/SKILL.md` itself.

## Roadmap — what's not in this version

**Phase 3** (planned for a follow-up build): eight additional references —

- `grc-cyber/references/`: `detection-and-response.md`, `security-architecture.md`, `vulnerability-management.md`
- `grc-privacy/references/`: `privacy-law.md`, `privacy-operations.md`
- `grc-risk/references/`: `risk-assessment.md`, `enterprise-risk.md`, `third-party-risk.md`, `business-continuity.md`

The domain `SKILL.md` files already cover these areas at the routing/principle level — Phase 3 fills in the deep playbooks.

## Version

**1.0.0** — initial release. Phase 1 + Phase 2 (spine + compliance framework playbooks). Built May 2026.
