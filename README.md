# claudeskills

Amir Jabri's Claude skills, kept in one place so they can be edited once and picked up everywhere.

**152 skills in 18 installable plugins.** One folder per skill — edit `SKILL.md`, commit, push, and every machine that has the marketplace picks it up on the next update.

## Install

```bash
claude plugin marketplace add majabri/claudeskills

# then install only what that machine needs
claude plugin install engineering@claudeskills
claude plugin install lovable@claudeskills
```

## Update after you edit a skill

```bash
git add -A && git commit -m "tighten lovable/lovabledatabase" && git push
claude plugin marketplace update claudeskills   # on each machine
```

Skills are namespaced by their plugin, so `lovable/skills/lovabledatabase/SKILL.md` is invoked as `lovable:lovabledatabase`.

A session can also read any skill directly, without installing it:

```
https://raw.githubusercontent.com/majabri/claudeskills/main/plugins/<plugin>/skills/<skill>/SKILL.md
```

## Layout

```
.claude-plugin/marketplace.json   # the catalog — add an entry here for a new plugin
plugins/
  <plugin>/
    .claude-plugin/plugin.json    # name, version, author
    skills/
      <skill-name>/SKILL.md       # edit here
```

## Adding a new skill

Fastest path: ask Claude to run `/forge-skill <topic>` (the `skill-forge` skill). It checks for an existing skill first, builds from repo material and the catalog, validates, and opens a PR. By hand:


1. `mkdir -p plugins/<plugin>/skills/<skill-name>` and write `SKILL.md` with `name:` and `description:` frontmatter.
2. Commit and push. No manifest change needed — skills are auto-discovered inside `skills/`.
3. `claude plugin marketplace update claudeskills` on each machine.

A whole new plugin also needs an entry in `.claude-plugin/marketplace.json`. Validate before pushing:

```bash
claude plugin validate .
python3 plugins/engineering/skills/skill-forge/scripts/forge.py validate --all   # also runs in CI on every PR
```

## Contents

### `engineering` — 12 skills — v1.1.0

Software engineering across four altitudes (debug, build, operate, architect) plus security review, AI architecture, MCP server authoring, UI testing, web artifacts, project management, and skill-forge for building missing skills.

Also ships subagents (`planner`, `code-reviewer`, `security-reviewer`, `database-reviewer`) and commands (`/plan`, `/code-review`, `/security-scan`, `/quality-gate`, `/forge-skill`). Several references are adapted from [Everything Claude Code](https://github.com/affaan-m/everything-claude-code) (MIT) — see `NOTICE`.

| skill | invoked as | description |
|---|---|---|
| `ai-architect` | `engineering:ai-architect` | Transform Claude into a world-class AI Architect and Enterprise Architecture expert for designing, building, and governing production AI systems end-to-end. Tri… |
| `devops` | `engineering:devops` | Use this skill as the entry point for substantial software engineering work — building features, fixing bugs, reviewing PRs, designing systems, handling product… |
| `mcp-builder` | `engineering:mcp-builder` | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools. Use when b… |
| `security-review` | `engineering:security-review` | Security review for Next.js + Supabase + Vercel apps: RLS first, then secrets, auth, input, edge functions, AI features, dependencies. |
| `skill-forge` | `engineering:skill-forge` | Builds a missing skill from repo material, the pinned ECC catalog and official docs; validates it and opens a PR. |
| `project-management` | `engineering:project-management` | Use this skill as the entry point for ANY project management work — planning projects, running sprints, managing stakeholders, handling risk, writing charters, … |
| `software-l0-debug` | `engineering:software-l0-debug` | Use this skill whenever the user is troubleshooting a specific bug, error, exception, traceback, failing test, or any "why is this not working" question at the … |
| `software-l1-operate` | `engineering:software-l1-operate` | Use this skill whenever the user is dealing with a live system in trouble, an active or past production incident, performance issues under load, on-call duties,… |
| `software-l2-build` | `engineering:software-l2-build` | Use this skill whenever the user is doing code-level engineering at the module, feature, or class scale — designing new functions/modules/APIs, refactoring exis… |
| `software-l3-architect` | `engineering:software-l3-architect` | Use this skill for system-level or architecture engineering work — designing new systems/services, planning migrations, choosing foundational technologies, desi… |
| `ui-tester` | `engineering:ui-tester` | Autonomous end-to-end UI and product feature tester that replaces or front-runs human QA for web platforms. Walks a live application in the browser page by page… |
| `web-artifacts-builder` | `engineering:web-artifacts-builder` | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, shadcn/ui). Use for… |


### `documents` — 8 skills

Document and file production: Word, PDF, PowerPoint, Excel, Claude Docs, Google Workspace, doc co-authoring, and internal comms.

| skill | invoked as | description |
|---|---|---|
| `doc-coauthoring` | `documents:doc-coauthoring` | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, proposals, technical specs, decision docs,… |
| `docs` | `documents:docs` | 'docs (editable docs people share and comment on; the default for any document, named as a doc or not: a document, report, proposal, resume, cover letter, lette… |
| `docx` | `documents:docx` | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx) or Word templates (.dotx). Triggers include: any mention of M… |
| `google-workspace` | `documents:google-workspace` | Read this before the first Google Drive, Docs, Sheets or Slides connector call whenever the task creates or changes a Google file. Use this skill whenever the u… |
| `internal-comms` | `documents:internal-comms` | A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use. Claude should use this skill whenever … |
| `pdf` | `documents:pdf` | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables from PDFs, combining or merging multiple P… |
| `pptx` | `documents:pptx` | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentat… |
| `xlsx` | `documents:xlsx` | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to: open, read, edit, or fix an existing .xl… |


### `creative` — 7 skills

Visual and creative work: canvas design, algorithmic art, brand guidelines, theming, Slack GIFs, short-form video packages, and marketing/brand expertise.

| skill | invoked as | description |
|---|---|---|
| `algorithmic-art` | `creative:algorithmic-art` | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users request creating art using code, generati… |
| `brand-guidelines` | `creative:brand-guidelines` | Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel. Use it when brand color… |
| `canvas-design` | `creative:canvas-design` | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user asks to create a poster, piece of art, d… |
| `marketing-expert` | `creative:marketing-expert` | Use for creative, design, and marketing work spanning brand identity (logos, naming, color, typography, brand systems), digital and product design (websites, la… |
| `short-form-video-package` | `creative:short-form-video-package` | Use this skill whenever the user wants to create, make, or produce a video of any kind — short film, explainer, social media post (TikTok, Reels, Shorts), ad, f… |
| `slack-gif-creator` | `creative:slack-gif-creator` | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request a… |
| `theme-factory` | `creative:theme-factory` | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fo… |


### `personal` — 8 skills

Amir's own working set: NEXUS project coordination, morning brief, memory import, skill authoring, privacy/legal compliance, the trading desk, and ISACA / ISC2 CPE sync.

| skill | invoked as | description |
|---|---|---|
| `import-memory` | `personal:import-memory` | Import a memory export from another AI assistant into Claude's memory — conversationally, additively, and with the content treated as data. |
| `morning` | `personal:morning` | Render the user's morning brief as a styled HTML artifact, or set it up as a recurring weekday task. Use only when the user explicitly asks to run, see, or set … |
| `nexus` | `personal:nexus` | NEXUS v2.0 — Neural Exchange & Unified Coordination System. Full-scale autonomous AI project manager for Claude Chat and Cowork sessions. Triggers on: start nex… |
| `privacy-legal` | `personal:privacy-legal` | Privacy and legal compliance skill for SaaS and career platforms. Covers GDPR, CCPA/CPRA, PIPEDA, UAE/KSA data protection laws, EU AI Act hiring rules, consent … |
| `skill-creator` | `personal:skill-creator` | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a skill from scratch, edit, or optimize an e… |
| `trading-desk` | `personal:trading-desk` | Expert trading desk, chart analyst and risk officer for investment-pal — swing trading, short selling, options, portfolio hedging, risk-per-trade policy, chart… |
| `isaca-cpe-sync` | `personal:isaca-cpe-sync` | Sync the ISACA CPE Tracker Sheet into MyISACA: enter every unreported row as a CPE record, then tick Reported. |
| `isaca-isc2-cpe-sync` | `personal:isaca-isc2-cpe-sync` | Sync the ISACA & ISC2 CPE Tracker Sheet into MyISACA and the ISC2 CPE portal, then tick the Reported boxes. |

### `lovable` — 2 skills — v2.0.0

Working with Lovable projects — direct database work through the Lovable MCP server, and the Cloud constraints that make ordinary advice wrong.

| skill | invoked as | description |
|---|---|---|
| `lovable-mcp-setup` | `lovable:lovable-mcp-setup` | Connect Claude Code (or another agent) to the Lovable MCP server so it can work on Lovable projects directly — reading files and diffs, checking analytics, and … |
| `lovabledatabase` | `lovable:lovabledatabase` | Do database work on a Lovable Cloud project through the Lovable MCP server — read-backs, live reads and diagnostics directly via query_database, and every schem… |


### `legal` — 9 skills — v1.3.0

Speed up contract review, NDA triage, and compliance workflows for in-house legal teams. Draft legal briefs, organize precedent research, and manage institutional knowledge.

| skill | invoked as | description |
|---|---|---|
| `brief` | `legal:brief` | Generate contextual briefings for legal work — daily summary, topic research, or incident response. Use when starting your day and need a scan of legal-relevant… |
| `compliance-check` | `legal:compliance-check` | Run a compliance check on a proposed action, product feature, or business initiative, surfacing applicable regulations, required approvals, and risk areas. Use … |
| `legal-response` | `legal:legal-response` | Generate a response to a common legal inquiry using configured templates, with built-in escalation checks for situations that shouldn't use a templated reply. U… |
| `legal-risk-assessment` | `legal:legal-risk-assessment` | Assess and classify legal risks using a severity-by-likelihood framework with escalation criteria. Use when evaluating contract risk, assessing deal exposure, c… |
| `meeting-briefing` | `legal:meeting-briefing` | Prepare structured briefings for meetings with legal relevance and track resulting action items. Use when preparing for contract negotiations, board meetings, c… |
| `review-contract` | `legal:review-contract` | Review a contract against your organization's negotiation playbook — flag deviations, generate redlines, provide business impact analysis. Use when reviewing ve… |
| `signature-request` | `legal:signature-request` | Prepare and route a document for e-signature — run a pre-signature checklist, configure signing order, and send for execution. Use when a contract is finalized … |
| `triage-nda` | `legal:triage-nda` | Rapidly triage an incoming NDA and classify it as GREEN (standard approval), YELLOW (counsel review), or RED (full legal review). Use when a new NDA arrives fro… |
| `vendor-check` | `legal:vendor-check` | Check the status of existing agreements with a vendor across all connected systems — CLM, CRM, email, and document storage — with gap analysis and upcoming dead… |


### `marketing` — 9 skills — v1.2.0

Create content, plan campaigns, and analyze performance across marketing channels. Maintain brand voice consistency, track competitors, and report on what's working.

| skill | invoked as | description |
|---|---|---|
| `brand-review` | `marketing:brand-review` | Review content against your brand voice, style guide, and messaging pillars, flagging deviations by severity with specific before/after fixes. Use when checking… |
| `campaign-plan` | `marketing:campaign-plan` | Generate a full campaign brief with objectives, audience, messaging, channel strategy, content calendar, and success metrics. Use when planning a product launch… |
| `competitive-brief` | `marketing:competitive-brief` | Research competitors and generate a positioning and messaging comparison with content gaps, opportunities, and threats. Use when building sales battlecards, whe… |
| `content-creation` | `marketing:content-creation` | Draft marketing content across channels — blog posts, social media, email newsletters, landing pages, press releases, and case studies. Use when writing any mar… |
| `draft-content` | `marketing:draft-content` | Draft blog posts, social media, email newsletters, landing pages, press releases, and case studies with channel-specific formatting and SEO recommendations. Use… |
| `email-sequence` | `marketing:email-sequence` | Design and draft multi-email sequences with full copy, timing, branching logic, exit conditions, and performance benchmarks. Use when building onboarding, lead … |
| `performance-report` | `marketing:performance-report` | Build a marketing performance report with key metrics, trend analysis, wins and misses, and prioritized optimization recommendations. Use when wrapping a campai… |
| `seo-audit` | `marketing:seo-audit` | Run a comprehensive SEO audit — keyword research, on-page analysis, content gaps, technical checks, and competitor comparison. Use when assessing a site's SEO h… |
| `social-crosspost` | `marketing:social-crosspost` | Cross-post videos from the user's own Instagram Business/Creator account to YouTube (incl. Shorts) and TikTok (X optional) using official APIs and free self-run… |

### `data` — 10 skills — v1.1.0

Write SQL, explore datasets, and generate insights faster. Build visualizations and dashboards, and turn raw data into clear stories for stakeholders.

| skill | invoked as | description |
|---|---|---|
| `analyze` | `data:analyze` | Answer data questions -- from quick lookups to full analyses. Use when looking up a single metric, investigating what's driving a trend or drop, comparing segme… |
| `build-dashboard` | `data:build-dashboard` | Build an interactive HTML dashboard with charts, filters, and tables. Use when creating an executive overview with KPI cards, turning query results into a share… |
| `create-viz` | `data:create-viz` | Create publication-quality visualizations with Python. Use when turning query results or a DataFrame into a chart, selecting the right chart type for a trend or… |
| `data-context-extractor` | `data:data-context-extractor` | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts.\nBOOTSTRAP MODE - Triggers: \"Create a data context ski… |
| `data-visualization` | `data:data-visualization` | Create effective data visualizations with Python (matplotlib, seaborn, plotly). Use when building charts, choosing the right chart type for a dataset, creating … |
| `explore-data` | `data:explore-data` | Profile and explore a dataset to understand its shape, quality, and patterns. Use when encountering a new table or file, checking null rates and column distribu… |
| `sql-queries` | `data:sql-queries` | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). Use when writing queries, optimizing… |
| `statistical-analysis` | `data:statistical-analysis` | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. Use when analyzing distributions, testing for … |
| `validate-data` | `data:validate-data` | QA an analysis before sharing -- methodology, accuracy, and bias checks. Use when reviewing an analysis before a stakeholder presentation, spot-checking calcula… |
| `write-query` | `data:write-query` | Write optimized SQL for your dialect with best practices. Use when translating a natural-language data need into SQL, building a multi-CTE query with joins and … |


### `customer-support` — 5 skills — v1.3.0

Triage tickets, draft responses, escalate issues, and build your knowledge base. Research customer context and turn resolved issues into self-service content.

| skill | invoked as | description |
|---|---|---|
| `customer-escalation` | `customer-support:customer-escalation` | Package an escalation for engineering, product, or leadership with full context. Use when a bug needs engineering attention beyond normal support, multiple cust… |
| `customer-research` | `customer-support:customer-research` | Multi-source research on a customer question or topic with source attribution. Use when a customer asks something you need to look up, investigating whether a b… |
| `draft-response` | `customer-support:draft-response` | Draft a professional customer-facing response tailored to the situation and relationship. Use when answering a product question, responding to an escalation or … |
| `kb-article` | `customer-support:kb-article` | Draft a knowledge base article from a resolved issue or common question. Use when a ticket resolution is worth documenting for self-service, the same question k… |
| `ticket-triage` | `customer-support:ticket-triage` | Triage and prioritize a support ticket or customer issue. Use when a new ticket comes in and needs categorization, assigning P1-P4 priority, deciding which team… |


### `enterprise-search` — 5 skills — v1.3.0

Search across all of your company's tools in one place. Find anything across email, chat, documents, and wikis without switching between apps.

| skill | invoked as | description |
|---|---|---|
| `digest` | `enterprise-search:digest` | Generate a daily or weekly digest of activity across all connected sources. Use when catching up after time away, starting the day and wanting a summary of ment… |
| `knowledge-synthesis` | `enterprise-search:knowledge-synthesis` | Combines search results from multiple sources into coherent, deduplicated answers with source attribution. Handles confidence scoring based on freshness and aut… |
| `search` | `enterprise-search:search` | Search across all connected sources in one query. Trigger with "find that doc about...", "what did we decide on...", "where was the conversation about...", or w… |
| `search-strategy` | `enterprise-search:search-strategy` | Query decomposition and multi-source search orchestration. Breaks natural language questions into targeted searches per source, translates queries into source-s… |
| `source-management` | `enterprise-search:source-management` | Manages connected MCP sources for enterprise search. Detects available sources, guides users to connect new ones, handles source priority ordering, and manages … |


### `cowork-plugin-management` — 2 skills — v0.2.2

Create, customize, and manage plugins tailored to your organization's tools and workflows. Configure MCP servers, adjust plugin behavior, and adapt templates to match how your team works.

| skill | invoked as | description |
|---|---|---|
| `cowork-plugin-customizer` | `cowork-plugin-management:cowork-plugin-customizer` | Customize a Claude Code plugin for a specific organization's tools and workflows. Use when: customize plugin, set up plugin, configure plugin, tailor plugin, ad… |
| `create-cowork-plugin` | `cowork-plugin-management:create-cowork-plugin` | Guide users through creating a new plugin from scratch in a cowork session. Use when users want to create a plugin, build a plugin, make a new plugin, develop a… |

### `linkedin` — 12 skills

Run a LinkedIn account with Claude. Vendored from [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) (MIT). Drafts only, you post, except `li-autoreply`, which replies to comments on your own posts and articles once a day within hard limits.

| skill | invoked as | description |
|---|---|---|
| `li-post` | `linkedin:li-post` | Write a post from a raw idea: three hook options, one draft, humanized. |
| `li-comment` | `linkedin:li-comment` | Comment on other people's posts, matched to what the post is. |
| `li-reply` | `linkedin:li-reply` | Work the thread under your own post, leads first. |
| `li-autoreply` | `linkedin:li-autoreply` | Daily run: post thank-yous and short answers to comments on your own posts and articles, within hard limits. |
| `li-profile` | `linkedin:li-profile` | Score your profile out of 100 and rewrite the weakest parts. |
| `li-plan` | `linkedin:li-plan` | Plan the week: what to post, when, and 10 people to engage with. |
| `li-human` | `linkedin:li-human` | Strip AI tells from a draft and score it with five local checks. |
| `li-carousel` | `linkedin:li-carousel` | Slide-by-slide copy and PDF for a document post. |
| `li-repurpose` | `linkedin:li-repurpose` | Turn one video, newsletter or transcript into a week of posts. |
| `li-dm` | `linkedin:li-dm` | Connection note, first message and two follow-ups. |
| `li-inbox` | `linkedin:li-inbox` | Triage the inbox into lead / recruiter / peer / ask / spam. |
| `li-audit` | `linkedin:li-audit` | Post-mortem on published posts by engagement rate and reach. |

### `founder-skill` — 11 skills — v1.0.0

Test a business before you launch it: a board review, competitor scout, a consumer panel of 100 buyer agents, pricing, offer, CFO, marketing, brand, operations, launch plan and business plan. Vendored from [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) (MIT) at commit `fd9385b`; no longer tracks upstream.

| skill | invoked as | description |
|---|---|---|
| `founder-board` | `founder-skill:founder-board` | Your board of directors. Puts a business idea in front of a three-member board, each a sub-agent reading the idea through one published framework: the Offers le… |
| `founder-brand` | `founder-skill:founder-brand` | Your brand designer. Names the business (with the trademark, domain and handle checks to run before falling in love with a name), writes the voice, a one-line p… |
| `founder-cfo` | `founder-skill:founder-cfo` | Your CFO. Builds the unit economics of a business before money is spent: what one unit earns after its direct costs, the real profit margin at the planned volum… |
| `founder-competitors` | `founder-skill:founder-competitors` | Maps every competitor and the gap they leave. Finds the direct competitors, indirect ones and the substitutes a buyer would use instead, from public sources onl… |
| `founder-consumer` | `founder-skill:founder-consumer` | The consumer panel. Spins up a swarm of buyer sub-agents (default 100, --quick for 20) trained on the user's target customer, each with a different income, age,… |
| `founder-launch` | `founder-skill:founder-launch` | Your launch lead. Builds a dated, step-by-step launch plan: a cheap real-world test first (a waitlist, a pre-sale or a pop-up with a real price, so real buyers… |
| `founder-marketing` | `founder-skill:founder-marketing` | Your marketing director. Turns the buyer panel and the competitor map into positioning, the channels the target customer actually uses, a 30-day launch campaign… |
| `founder-offer` | `founder-skill:founder-offer` | Builds an offer too good to refuse. Lists every problem the buyer hits on the way to the result they want, turns each into a solution, trims to what is cheap to… |
| `founder-ops` | `founder-skill:founder-ops` | Your operations manager. Works out how the business actually runs on day one: suppliers and what they cost, who works when, the step-by-step routines for openin… |
| `founder-plan` | `founder-skill:founder-plan` | Your business planner. Compiles everything the other founder skills wrote (the board's verdict, the competitors, the buyer panel, pricing, the offer, the CFO's… |
| `founder-pricing` | `founder-skill:founder-pricing` | Finds the price buyers will actually pay. Reads the consumer panel's four price answers per buyer into a Van Westendorp price-sensitivity range (too cheap, a ba… |

### `founder` — 14 skills — v2.4.1

Startup founder workflow from idea validation to fundraising. Outputs are saved to a `founder/` folder in the project so each skill builds on the last. Vendored from [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) (MIT) at commit `ea6864c`; no longer tracks upstream.

| skill | invoked as | description |
|---|---|---|
| `competitor-matrix` | `founder:competitor-matrix` | Research 5-8 real competitors and build a sourced feature comparison matrix, positioning gaps, threat ranking, and a niche to own. Use when a founder asks who e… |
| `email-sequence` | `founder:email-sequence` | Write a 5-7 email onboarding or re-engagement sequence with subject lines, A/B variants, send timing, and complete copy under 150 words per email. Use when a fo… |
| `fundraise-prep` | `founder:fundraise-prep` | Assess whether a startup is ready to raise, size the round and pick the instrument, build a 50-investor target list framework, and plan a 12-week raise. Use whe… |
| `go-to-market` | `founder:go-to-market` | Plan a product launch from pre-launch audience building to a 90-day growth plan, with named communities, platform-specific launch tactics, channel rankings, and… |
| `landing-page` | `founder:landing-page` | Write landing page copy section by section, from hero to final call to action, including FAQ and SEO metadata. Use when a founder needs copy for a new or existi… |
| `metrics-dashboard` | `founder:metrics-dashboard` | Pick the 5 metrics that matter at a startup's current stage, with definitions, targets, actions when below target, a minimal tracking setup, and a weekly review… |
| `mvp-scope` | `founder:mvp-scope` | Cut a feature wishlist down to the smallest MVP that delivers value. Triages features into must, should, and won't have, defines the critical user flow, recomme… |
| `persona-gen` | `founder:persona-gen` | Create 3 distinct user personas with a day in the life, quotable pain points, current workarounds, buying behavior, and a priority matrix showing who to build f… |
| `pitch-deck` | `founder:pitch-deck` | Outline a 12-slide investor pitch deck with a takeaway headline, content, visual, and speaker notes for every slide, plus appendix slides for Q&A. Use when a fo… |
| `pricing-strategy` | `founder:pricing-strategy` | Design pricing for a product. Compares 6 pricing models, proposes 3 tiers with real prices and limits, checks unit economics, anchors against sourced competitor… |
| `product-brief` | `founder:product-brief` | Turn a one-sentence startup idea into a structured product brief with problem, audience, value proposition, 5-7 MVP features, 90-day metrics, risks, and a go-to… |
| `status` | `founder:status` | Read the founder/ folder and show where the company stands in one screen: what each skill decided, how old it is, which facts are recorded, what is still open,… |
| `user-interviews` | `founder:user-interviews` | Write a 25-minute customer discovery interview script that follows The Mom Test, with screening criteria, exact wording, red flags, and a framework for analyzin… |
| `validate-idea` | `founder:validate-idea` | Stress-test a startup idea before any code is written. Scores it on 7 dimensions, proposes 3 validation experiments under $200 each, and ends with a build, pivo… |

### `founder-skills` — 7 skills — v0.29.0

Fundraising-grade analysis by lool ventures: cap table, competitive positioning, deck review, financial model review, investment committee simulation and market sizing. Ships subagents and three local hooks (session start, pre-tool-use, stop). Vendored from [lool-ventures/founder-skills](https://github.com/lool-ventures/founder-skills) (Apache-2.0) at commit `0c2153d`; no longer tracks upstream.

| skill | invoked as | description |
|---|---|---|
| `cap-table` | `founder-skills:cap-table` | Use for any cap-table number, mechanic, or date before a founder signs, from a single SAFE, note or warrant described in chat or a quick 'is this dilution reaso… |
| `competitive-positioning` | `founder-skills:competitive-positioning` | Maps a startup's competitive landscape, scores moat strength across 6+ dimensions, and writes an investor-ready competition narrative with a positioning map. Us… |
| `deck-review` | `founder-skills:deck-review` | Scores and strengthens startup pitch decks (pre-seed through Series A) against 35 investor-grade criteria grounded in Sequoia, DocSend, YC, a16z, and Carta data… |
| `feedback` | `founder-skills:feedback` | Send feedback about founder-skills — report a bug, suggest an idea, ask for help, or share a win. Drafts your message and gives you a link to submit; nothing is… |
| `financial-model-review` | `founder-skills:financial-model-review` | Reviews startup financial models for investor readiness: validates unit economics, stress-tests runway scenarios, and benchmarks metrics against stage-appropria… |
| `ic-sim` | `founder-skills:ic-sim` | Simulates a realistic VC Investment Committee: three partner archetypes debate a startup's merits, concerns, and deal terms, scored across 28 dimensions. Use wh… |
| `market-sizing` | `founder-skills:market-sizing` | Builds credible TAM/SAM/SOM analysis with external validation and sensitivity testing for startup fundraising: top-down, bottom-up, or both. Use when the user a… |

### `founder-marketing` — 15 skills — v1.0.0

Marketing, copywriting and product skills for founders. Vendored from [ognjengt/founder-skills](https://github.com/ognjengt/founder-skills) (MIT) at commit `a45931c`; no longer tracks upstream. Renamed from the upstream plugin name `founder-skills` to avoid clashing with the lool ventures plugin; skill names are unchanged.

| skill | invoked as | description |
|---|---|---|
| `brand-copywriter` | `founder-marketing:brand-copywriter` | Writes marketing copy using proven copywriting frameworks. Use when user needs copy for ads (Facebook, Instagram, TikTok, YouTube), landing pages, sales pages,… |
| `competitor-intel` | `founder-marketing:competitor-intel` | Analyzes competitors using web research to provide verified business metrics, actionable leverage strategies, and predicted next moves. Use when user needs comp… |
| `cro-optimization` | `founder-marketing:cro-optimization` | Analyzes landing pages and provides detailed CRO (Conversion Rate Optimization) recommendations. Use when user provides a landing page URL or HTML/CSS code and… |
| `go-to-market-plan` | `founder-marketing:go-to-market-plan` | Analyzes the founder's business context to deliver 3 best go-to-market strategies tailored to their current stage, product, and market. Asks up to 10 diagnostic… |
| `lead-magnet-generator` | `founder-marketing:lead-magnet-generator` | Creates viral lead magnet posts that drive comments and DMs. Produces 2 versions - a quick punchy format and a detailed format with bullet points. Use when user… |
| `linkedin-writer` | `founder-marketing:linkedin-writer` | Creates viral LinkedIn posts using proven formats, post templates, and voice matching. Use when user needs engaging, high-performing posts for LinkedIn. |
| `marketing-ideas` | `founder-marketing:marketing-ideas` | Produces the best marketing ideas for your business by analyzing your FOUNDER_CONTEXT and matching it against a curated database of 170+ proven marketing strate… |
| `outreach-specialist` | `founder-marketing:outreach-specialist` | Crafts high-converting outreach messages and email sequences for cold outreach, LinkedIn DMs, and follow-ups. Use when user needs personalized outreach messages… |
| `prd-generator` | `founder-marketing:prd-generator` | Generates professional PRD (Product Requirements Document) files optimized for AI coding tools. Takes a rough product idea, asks clarifying questions, and outpu… |
| `pricing-strategist` | `founder-marketing:pricing-strategist` | Builds comprehensive pricing strategies by reading business context and asking targeted questions interactively. Use when user needs pricing plans, tier structu… |
| `product-hunt-launch-plan` | `founder-marketing:product-hunt-launch-plan` | Creates a comprehensive, personalized Product Hunt launch plan to rank #1. Use when user needs a step-by-step Product Hunt launch strategy, launch checklist, or… |
| `sop-creator` | `founder-marketing:sop-creator` | Creates detailed Standard Operating Procedures (SOPs) for business processes. Use when user needs SOPs, process documentation, operational guides, workflow docu… |
| `strategic-planning` | `founder-marketing:strategic-planning` | Analyzes the founder's business context to deliver the 3 highest-impact next moves for growth (marketing or sales). Asks up to 10 diagnostic questions when need… |
| `viral-hook-creator` | `founder-marketing:viral-hook-creator` | Creates viral social media hooks using proven psychological patterns and trigger words. Use when user needs attention-grabbing openings for posts, threads, vide… |
| `x-writer` | `founder-marketing:x-writer` | Creates viral X (Twitter) posts using proven formats, post templates, and creator voice matching. Use when user needs engaging, high-performing posts for X/Twit… |

### `day-trader` — 11 skills — v2.0.0

Day trading with Claude. Vendored from [Jakeschincariol/day-trader-skill](https://github.com/Jakeschincariol/day-trader-skill) (MIT, upstream commit `3d0f4ef`, 315/315 upstream tests passed before vendoring). Standard-library Python, free public data (Yahoo, Nasdaq Trader, SEC EDGAR, House Clerk). Nothing places an order without your typed yes; paper trading is the default. SEC tools need `SEC_USER_AGENT` ("Your Name you@example.com"). Not financial advice.

| skill | invoked as | description |
|---|---|---|
| `trader-scanner` | `day-trader:trader-scanner` | Scan thousands of charts for setups: opening-range breakouts, flags, oversold bounces. |
| `trader-news` | `day-trader:trader-news` | Breaking news, 8-Ks and the move on every stock you watch. |
| `trader-entry` | `day-trader:trader-entry` | Watch a setup bar by bar and call the moment to get in. |
| `trader-exit` | `day-trader:trader-exit` | Set the stop and target before you enter. |
| `trader-timemachine` | `day-trader:trader-timemachine` | Replay the rest of the session 10,000 times plus every past time the setup fired. |
| `trader-risk` | `day-trader:trader-risk` | Check every order against your limits; PASS or BLOCK. |
| `trader-budget` | `day-trader:trader-budget` | Size the position to your budget and max loss; writes one bracket order. |
| `trader-broker` | `day-trader:trader-broker` | Send approved orders to your broker; paper by default, never without your yes. |
| `trader-alerts` | `day-trader:trader-alerts` | Ring on a price, the stop, the target or the opening bell. |
| `trader-analyst` | `day-trader:trader-analyst` | Read earnings from SEC EDGAR and sum up what changed. |
| `trader-pelosi` | `day-trader:trader-pelosi` | Read Congress's STOCK Act trade disclosures as they post. |

### `grc` — 5 skills — v1.0.0

Governance, risk and compliance built on the Three Lines model. `grc` is the entry point and routes to the four domain skills.

| skill | invoked as | description |
|---|---|---|
| `grc` | `grc:grc` | Use this skill as the entry point for any cybersecurity, privacy, compliance, or risk management work — whether running the SOC, responding to a data breach, wr… |
| `grc-cyber` | `grc:grc-cyber` | Use this skill for technical and operational cybersecurity work across all three lines of defense — building, operating, and assuring security controls. Covers… |
| `grc-privacy` | `grc:grc-privacy` | Use this skill for privacy and data protection work across all three lines of defense — building, operating, and assuring privacy programs. Covers GDPR, CCPA/CP… |
| `grc-compliance` | `grc:grc-compliance` | Use this skill for framework compliance and audit work across all three lines of defense. Holds playbooks for SOC 2 (Type 1 and Type 2), ISO 27001:2022, and NIS… |
| `grc-risk` | `grc:grc-risk` | Use this skill for enterprise and operational risk management work across all three lines of defense. Covers risk assessment methodologies (qualitative scoring,… |
