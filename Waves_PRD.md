# Waves Intelligence, Brand & Growth System: Product Requirements Document

Version: 1.0
Status: Draft for approval
Owner: Yasser (decision authority)
Executor: Hermes Agent (multi-agent system, orchestrated by Waves Conductor)
Location: Hurghada, Red Sea, Egypt
Assets: Waves Island and Waves Beach Club

---

## 1. Overview

### 1.1 Purpose
Build a complete, evidence-based system that takes Waves from market understanding to a distinctive brand, a digital presence, and ongoing growth. Every decision is traceable to sourced research and approved by Yasser at defined gates.

### 1.2 Problem
Waves operates in a crowded beach club and island day-trip market in Hurghada. Competitors look and sound alike, marketing is fragmented across website, search, and social, and decisions are made without a shared evidence base. Waves needs a clear, defensible position and the tools to execute it consistently.

### 1.3 Goal
Make Waves the most distinctive, high-desire lifestyle destination in Hurghada, not another generic beach club or island day trip.

### 1.4 Success Metrics (program level)
- Positioning approved (G2) with rejected options logged.
- Brand v1.0 locked (G3), passing accessibility and distinctiveness checks.
- Waves' digital scorecard meets or exceeds the top competitor on every critical criterion on the date of each quarterly audit.
- Booking conversion rate from website visits (baseline set in Phase 1, target set at G1).
- Share of AI-assistant answers for target queries where Waves is named (baseline set in Phase 1).
- Content production time per week (target set at G4).
- Zero unapproved public posts during the first 60 days of publishing.

---

## 2. Users and Roles

| Role | Who | Responsibility |
|---|---|---|
| Decision authority | Yasser | Approves every phase gate, brand decisions, and public content during the approval period |
| Conductor | Hermes agent | Roadmap, gates, Decision Log, routing |
| Specialist agents | Hermes agents | Research, audits, brand, product, content, automation, reporting (see section 6) |
| Guest (indirect) | Tourists and local/expat visitors | The audience the website, content, and entrance experience serve |
| Staff (QR app) | Entrance and management staff | Use the QR scanning app daily |

---

## 3. Scope

### 3.1 In scope
- Market study and competitor research (business and brand)
- Link and content collection for all competitors
- Audit of Waves and competitors: website, search, AI visibility, local listings, social channels
- Positioning options and selection
- Brand system: color, typography, tone of voice, guidelines, logo direction
- Design system generator
- Marketing website (spec, build, launch)
- QR entrance scanning app (separate track)
- Social plan, caption, image, and video brief and prompt generation
- Content scheduling and publishing (with approval controls)
- Reporting and recurring performance tracking

### 3.2 Out of scope (for v1.0)
- Paid advertising campaign management (can be added in P7)
- Customer relationship management (CRM) and loyalty program
- Payment processing for bookings (use the existing provider; the website links into it)
- Hiring, legal contracts, and financial planning
- Unofficial social automation, scraping that breaks platform terms, or account sharing

### 3.3 Non-goals
- Copying competitor visuals, copy, or positioning
- Publishing any content without the approval rules in section 8.3

---

## 4. Principles

1. **Evidence before opinion.** Every claim is sourced, dated, and rated for confidence. Unknowns are marked, not filled in.
2. **Differentiation first.** Brand, content, and digital work all trace back to the approved positioning.
3. **Human decisions at gates.** Agents propose. Yasser decides.
4. **Build what is needed now.** Agents, skills, and tools activate when their phase passes.
5. **Bilingual by design.** English and Arabic are written separately, not translated word for word.
6. **Security and privacy by default.** Personal data is minimized. Security-sensitive tools have a threat model before build.
7. **Reusable over one-off.** Repeated work becomes a skill or tool.

---

## 5. Phases and Gates

| Phase | Name | Output | Gate to exit |
|---|---|---|---|
| P1 | Intelligence | Market study, competitor research (business and brand), link and content archive, Waves and competitor audits, synthesis | G1 |
| P2 | Differentiation | 3 to 5 positioning options with trade-offs; one selected | G2 |
| P3 | Brand System | Color, type, tone of voice, guidelines, logo direction (v1.0) | G3 |
| P4 | Digital Foundation | Design system, website spec and build, search and AI visibility base, QR app spec and threat model | G4 |
| P5 | Content & Social Engine | Social plan, content generation, approval workflow, scheduling | Ongoing (review each cycle) |
| P6 | Automation & Reporting | Automated pipelines, recurring reports, KPI dashboard | Ongoing |
| P7 | Ongoing Growth | Quarterly audits, content production, optimization, performance tracking | Ongoing |

Gate definitions:
- **G1 (P1 → P2):** All P1 outputs complete. Every shortlisted competitor passes the link and content completion check. Every gap is resolved or logged as UNKNOWN with a plan. Yasser approves the synthesis.
- **G2 (P2 → P3):** Yasser approves one named positioning option in writing. Rejected options and reasons are logged.
- **G3 (P3 → P4):** Brand v1.0 complete (color, type, tone, guidelines, logo direction). Color pairs pass WCAG AA in light and dark mode. Primary color distance from nearest competitor primary is measured and logged. Fonts pass licensing, Arabic support, and performance checks. Voice passes the bilingual test. Distinctiveness check complete. Yasser approves in writing.
- **G4 (P4 → P5):** Digital foundation spec approved. Design system passes component checks. Website scorecard critical criteria met before launch. QR app threat model approved (if the QR track has started).

---

## 6. Agents

### 6.1 Active in Phase 1
| Agent | Responsibility |
|---|---|
| Waves Conductor | Roadmap, gates, Decision Log, routing, `/gate check` |
| Market Researcher | Market size, demand, seasonality, trends |
| Competitor Intelligence Agent | Business model, pricing, offers, operations, reviews |
| Brand & Digital Auditor | Brand, website, search, AI visibility, social audits |
| Local Market Specialist | Hurghada and Red Sea context, Arabic-language sources |

### 6.2 Activated by phase
| Agent | Phase | Responsibility |
|---|---|---|
| Differentiation Strategist | P2 | Positioning options and trade-offs |
| Brand Architect | P3 | Brand system (color, type, tone, guidelines) |
| Digital Product Lead | P4 | Design system, website spec and build, QR app spec |
| Content Director | P5 | Pillars, calendars, content briefs |
| Social Media Strategist | P5 | Social plans and platform strategy |
| Growth & Visibility Agent | P4 base, P7 ongoing | SEO, AEO, GEO, ads |
| Automation & Ops Agent | P5 after proof, P6 | Scheduler, publisher, pipelines |
| Reporting & Insights Agent | P6 | KPI dashboard, weekly and monthly reports |

### 6.3 On-demand subagents
Pricing and Offer Analyzer, Visual Identity Extractor, Social Performance Analyst, Competitor Content Auditor, Local Arabic Insight Gatherer, Report Compiler, Caption and Script Generator.

---

## 7. Functional Requirements

Requirement IDs are used in the prompt and in the build plan.

### 7.1 Market Study (FR-MKT)
- **FR-MKT-01:** Produce market size and structure for beach clubs, island day trips, water activities, spa, and restaurant in Hurghada and the Red Sea.
- **FR-MKT-02:** Document demand: tourist arrivals and source markets, seasonality by month, booking windows, average spend.
- **FR-MKT-03:** Document trends and openings or closures over the last 12 to 24 months.
- **FR-MKT-04:** Use official statistics, industry reports, press, travel platforms, and Arabic-language sources. Log every source in `01b_Market_Research_Log.md`.
- **FR-MKT-05:** Output `01_Market_Intelligence.md` with a demand calendar and a list of unknowns.

### 7.2 Competitor Research (FR-CMP)
- **FR-CMP-01:** Shortlist 8 to 12 competitors, each with a stated reason for inclusion.
- **FR-CMP-02 (business):** For each competitor, document business model, ownership, offer and pricing (currency and date on every price), operations, guest reviews (grouped by theme, with sample size and date range), distribution partners, and recent moves.
- **FR-CMP-03 (brand):** For each competitor, document stated positioning (quoted and sourced), tone, visual identity (logo, palette with hex values, type impression, photography style), messaging hierarchy and languages used, emotional territory, and gaps.
- **FR-CMP-04:** Output `02_Competitor_Database.md` (fixed template per competitor), `02b_Competitor_Brand_Audits.md`, and a brand map of tone and price.

### 7.3 Competitor Link and Content Collection (FR-COL)
- **FR-COL-01:** For each competitor, build a master link index (`links.md`) covering website and subpages, all social profiles, Google Business Profile, Apple Maps, travel and booking platforms, resellers, partner pages, press, and menus.
- **FR-COL-02:** Capture web pages as cleaned text, headings, meta data, offers, and desktop and mobile screenshots.
- **FR-COL-03:** Capture the last 90 days of social posts with URL, date, format, caption, hashtags, tags, engagement shown, and thumbnail. Save top 10 and bottom 10 in full.
- **FR-COL-04:** Capture the most recent 100 reviews per platform with date, rating, and text. Exclude reviewer personal data.
- **FR-COL-05:** Capture press articles and menus or price lists (original files plus transcriptions).
- **FR-COL-06:** Store captures in `History/competitors/<name>/` with `manifest.csv` (URL, capture date, method, content hash). Captures are immutable and dated.
- **FR-COL-07:** Mark blocked or dead sources as `BLOCKED` or `DEAD` with a reason. Collection respects robots.txt and terms of service, uses no logins or bypasses, and is rate-limited.
- **FR-COL-08:** Media is stored for internal reference only and is never republished.

### 7.4 Digital Audits (FR-AUD)
- **FR-AUD-01 (Waves baseline):** Audit website, search, AI visibility, local listings, and each social channel for Waves. Output `01a_Waves_Current_Audit.md` with a prioritized fix list.
- **FR-AUD-02 (competitors):** Run the same audit on every shortlisted competitor using identical criteria. Output `02a_Competitor_Digital_Audits.md` as a side-by-side scorecard, with evidence cited for every score.
- **FR-AUD-03 (website criteria):** Technical SEO, mobile Core Web Vitals, content depth, booking conversion path, bilingual coverage, trust signals, tracking presence.
- **FR-AUD-04 (search criteria):** Branded and non-branded visibility, local listing completeness, review rating, and review response rate.
- **FR-AUD-05 (AI visibility):** Test a defined set of guest questions in AI assistants (for example: best beach club in Hurghada, what to do on an island day trip, day pass prices). Record the answer text, date, and whether each business is named.
- **FR-AUD-06 (social criteria):** Cadence, format mix, engagement rate (method stated), brand consistency, paid presence (checked in public ad libraries where available).
- **FR-AUD-07 (brand criteria):** Distinctiveness and voice consistency.
- **FR-AUD-08 (repeatability):** The audit runs the same way every time. Two runs on the same data produce the same scores.
- **FR-AUD-09 (recurrence):** Re-run quarterly. Flag competitor changes (new offer, price change, campaign, rating drop) in `09_Reporting_KPIs.md`.

### 7.5 Synthesis (FR-SYN)
- **FR-SYN-01:** Identify where Waves leads, lags, or is invisible compared to competitors.
- **FR-SYN-02:** Identify gaps no competitor fills clearly. These are candidate differentiation territories.
- **FR-SYN-03:** List quick wins Waves can act on before brand work.
- **FR-SYN-04:** List all UNKNOWN items with the method that would resolve each.
- **FR-SYN-05:** Each recommendation has an owner and a confidence level.

### 7.6 Positioning (FR-POS)
- **FR-POS-01:** Generate 3 to 5 positioning options, each with target guest, promise, proof, emotional territory, and trade-offs.
- **FR-POS-02:** Show which competitor territory each option avoids.
- **FR-POS-03:** Yasser selects one at G2. Rejected options are logged with reasons.

### 7.7 Brand System (FR-BRD)
- **FR-BRD-01 (color):** Generate 3 to 5 palette directions tied to the positioning. Measure ΔE 2000 between Waves' primary and the nearest competitor primary. Working threshold: 20 or more, to be validated in practice.
- **FR-BRD-02:** Build primary, secondary, accent, neutral (minimum four steps), and semantic colors as design tokens with hex, RGB, and CMYK.
- **FR-BRD-03:** Every color pair passes WCAG AA (4.5:1 body text, 3:1 large text and UI) in light and dark mode. Dark mode is designed separately.
- **FR-BRD-04:** Flag colors with strong religious, political, or mourning associations in target markets for Yasser's review.
- **FR-BRD-05 (typography):** Shortlist 3 to 5 pairings. Each must support Arabic natively, have commercial web and print licensing, and perform acceptably on the web. Define the scale and bilingual pairing rules.
- **FR-BRD-06 (tone of voice):** Define 3 to 5 voice attributes, each with "we are" and "we are not" examples. Build a word bank with forbidden competitor clichés.
- **FR-BRD-07:** Write sample copy in each voice attribute for hero, social caption, menu description, service reply, event announcement, and cancellation notice.
- **FR-BRD-08 (bilingual voice):** Define Arabic register and dialect rules, transliteration of the brand name, and rewriting (not translation) rules.
- **FR-BRD-09 (per channel):** Define voice adjustments for Instagram, TikTok, website, review replies, and WhatsApp.
- **FR-BRD-10:** Distinctiveness check: 5 to 10 target-audience respondents identify brand, category, and feeling. Results are labeled as a small sample, not statistical proof.
- **FR-BRD-11:** Version all brand outputs (v1.0, v1.1, v2.0) with logged reasons for change.

### 7.8 Design System Generator (FR-DS)
- **FR-DS-01:** Output design tokens as machine-readable files (color, type, spacing, radius, elevation, motion), with light and dark values.
- **FR-DS-02:** Component library: buttons, inputs, cards, navigation, booking flow, ticket and QR display, forms.
- **FR-DS-03:** Bilingual layout rules: RTL behavior, Arabic type scale, mirrored icons where needed.
- **FR-DS-04:** Export to web (CSS variables or equivalent), mobile, design file, and social and print templates.
- **FR-DS-05:** No raw hex or pixel values in components. All values come from tokens.
- **FR-DS-06:** Every component is checked in light and dark mode and in Arabic and Latin.

### 7.9 Marketing Website (FR-WEB)
- **FR-WEB-01 (pages):** Home, island, beach club, dive center, spa, restaurant, events, pricing, booking, FAQ, location, contact, press, legal.
- **FR-WEB-02 (bilingual):** English and Arabic with RTL layout and separately written copy.
- **FR-WEB-03 (booking):** Booking path designed for conversion. Prices, inclusions, and cancellation terms are visible before checkout.
- **FR-WEB-04 (search):** Structured data, clean URLs, sitemap, local business markup, and question-and-answer content for AI-assistant queries.
- **FR-WEB-05 (performance):** Performance budget set in the spec. Mobile Core Web Vitals in the "good" range.
- **FR-WEB-06 (tracking):** Analytics and conversion events. Cookie consent defaults to the most privacy-preserving option.
- **FR-WEB-07 (accessibility):** WCAG AA.
- **FR-WEB-08 (process):** Spec approved before build. Scorecard check before launch. Rollback plan written before launch.

### 7.10 QR Entrance Scanning App (FR-QR)
Separate track. No build starts without an approved threat model.
- **FR-QR-01:** QR codes contain a signed token, not personal data. Validation happens on the server.
- **FR-QR-02:** One-time use. A second scan of the same ticket is rejected.
- **FR-QR-03:** Rotating or time-limited tokens. Screenshots and forwarded codes cannot be reused.
- **FR-QR-04:** Replay protection and rate limiting on the validation endpoint.
- **FR-QR-05:** Role-based staff access. Scanners validate. Managers can override or refund. Every override logs the staff identity.
- **FR-QR-06:** Offline scanning with a secure local cache. Sync on reconnect. Conflict rules defined in advance.
- **FR-QR-07:** Audit log for every scan, including rejected scans and reasons.
- **FR-QR-08:** Data minimization. Comply with Egypt's Personal Data Protection Law (Law No. 151 of 2020) and applicable EU rules for European guests. Legal review before launch.
- **FR-QR-09:** Independent security review before launch covering authentication, token design, and data storage.
- **FR-QR-10:** Penetration-style tests confirm that copied codes, replayed scans, forged tokens, and unauthorized overrides are rejected. Results logged.

### 7.11 Social Plan and Content Generator (FR-SOC)
- **FR-SOC-01 (plan):** Monthly and weekly calendars built from content pillars, the demand calendar, seasonal moments, and the Phase 1 social audit.
- **FR-SOC-02 (captions):** English and Arabic captions written separately, following the voice rules. Include hook, body, call to action, hashtags (from the hashtag strategy, not copied from competitors), and location tags.
- **FR-SOC-03 (image briefs):** Subject, composition, lighting, color use, brand tokens, and what to avoid.
- **FR-SOC-04 (video briefs):** Shot list, duration, on-screen text in both languages, audio direction, captions.
- **FR-SOC-05 (generation prompts):** Image and video prompts built from briefs and brand tokens, with negative prompts, aspect ratio per platform, and brand hex values.
- **FR-SOC-06 (alt text):** Provided for every visual.
- **FR-SOC-07 (quality gate):** Every output passes the content quality gate: brand voice, facts, prices, dates, Arabic accuracy against source.
- **FR-SOC-08 (traceability):** Every output carries `brand_version`.
- **FR-SOC-09 (compliance):** No copied or closely imitated competitor visuals. Generated imagery that could misrepresent the venue is flagged. AI-generated content is labeled where platform rules or law require it.

### 7.12 Scheduler and Publisher (FR-PUB)
- **FR-PUB-01:** Drafts enter a review queue with a platform-by-platform preview.
- **FR-PUB-02:** Approval is recorded with approver name, date, and edits.
- **FR-PUB-03:** Approved content is scheduled for the best-performing window from the audit.
- **FR-PUB-04:** Publishing uses official platform APIs or an approved scheduling service only.
- **FR-PUB-05:** After posting, the system records the live URL and confirms the post is live.
- **FR-PUB-06:** First 60 days: no auto-publishing. Every post is approved by a person.
- **FR-PUB-07:** After 60 days: auto-publishing only for content types Yasser marks as safe. Event announcements, pricing, and incident notices stay human-approved.
- **FR-PUB-08:** Kill switch stops all queued posts immediately. Tested before any automation goes live.
- **FR-PUB-09:** Failed posts retry a limited number of times, then escalate. No accidental duplicate posts.
- **FR-PUB-10:** All posts, edits, approvals, failures, and kill-switch events logged in `08_Automation_Workflows.md`.

### 7.13 Reporting and Performance (FR-RPT)
- **FR-RPT-01:** KPI dashboard covering website, search, AI visibility, social, bookings, and content output.
- **FR-RPT-02:** Weekly report and monthly report. Each ends with recommendations and owners.
- **FR-RPT-03:** Quarterly competitor scorecard re-run (FR-AUD-09).
- **FR-RPT-04:** Every metric records its source tool and date. Third-party estimates are labeled as estimates.

---

## 8. Non-Functional Requirements

### 8.1 Evidence and data quality
- Every data point has source, retrieval date, confidence (High, Medium, Low), and season where seasonal.
- Data older than 90 days is marked POTENTIALLY OUTDATED.
- Metrics from different tools are labeled as non-comparable.
- Low-confidence, high-impact claims go to `11_Open_Questions.md` and are not promoted to Knowledge.

### 8.2 Memory and records
- Four memory layers: working, project (Layer 2 files), knowledge, episodic (History).
- Layer 2 is the single source of truth. Updated before any other record.
- History is append-only. Archive, never delete.
- Decision Log records date, decision, rationale, and rejected alternatives.

### 8.3 Permissions and human approval
- **Allowed without approval:** public web research, reading public profiles and websites, connected read-only data tools, writing to Layer 2 and History, drafting skills.
- **Requires Yasser's explicit approval:** publishing or scheduling content (first 60 days: all content), contacting competitors, vendors, or customers, engaging with accounts, spending money, creating accounts, changing live websites or profiles, logging into any non-connected account.
- **Agent write permissions:** each agent writes only to the Layer 2 files assigned by the Conductor.

### 8.4 Security and privacy
- No login walls, paywalls, or bot checks bypassed. No use of another person's account.
- Competitor media is for internal reference only.
- Personal data in reviews (names, photos) is not stored or reported.
- QR app: personal data minimized, token-based, audit logged, threat model before build.

### 8.5 Bilingual
- English and Arabic are both first-class. Arabic is checked for accuracy, register, and transliteration. Copy is rewritten per language.

### 8.6 Accessibility
- WCAG AA for website, app, and brand color pairs.

### 8.7 Performance
- Website mobile Core Web Vitals in the "good" range (budget set in spec).

### 8.8 Platform compliance
- Automation uses official APIs or approved schedulers only. Platform terms checked before each build.

---

## 9. Tool Specifications (summary)

| Tool | Phase | Owner | Success test |
|---|---|---|---|
| Competitor Digital Audit Engine | P1, recurring P7 | Brand & Digital Auditor | Reproducible scores; every score linked to evidence |
| Design System Generator | P4 (after G3) | Brand Architect + Digital Product Lead | Components pass both modes and WCAG AA |
| Marketing Website Builder | P4 (after spec approval) | Digital Product Lead | Scorecard critical criteria met before launch |
| QR Entrance App | Separate track, after threat model | Digital Product Lead + security reviewer | All rejection tests pass; security review signed off |
| Social Plan & Content Generator | P5 (after G4) | Social Media Strategist + Content Director | A full week of content passes quality gate without rewrites |
| Scheduler & Publisher | P5 (after content workflow proven) | Automation & Ops Agent | Scheduled post goes live at set time; kill switch stops a queued post |

### 9.1 "Better than all competitors" definition
- Waves must lead or match the top competitor on every criterion marked critical.
- Waves must lead on at least [N] criteria overall (N set by Yasser at G1).
- Every criterion where a competitor leads becomes a backlog item with an owner and deadline.
- A claim is valid only for the date it was measured. Re-run quarterly.

---

## 10. Commands

| Area | Commands |
|---|---|
| Conductor | `/conduct status`, `/gate check`, `/log decision` |
| Research | `/research start`, `/research market`, `/research competitors`, `/research brand`, `/research pricing`, `/research reviews` |
| Collection | `/collect competitor [name]`, `/collect status` |
| Audit | `/audit waves`, `/audit competitors` |
| Positioning | `/strategy differentiate`, `/strategy lock` |
| Brand | `/brand build`, `/brand colors`, `/brand tone`, `/brand guidelines`, `/brand consistency`, `/brand logo` |
| Digital | `/design build`, `/web spec`, `/web build`, `/qr threat-model` |
| Content | `/social plan [week/month]`, `/content brief [topic]`, `/content create [type]`, `/social caption`, `/content critique [file]` |
| Publishing | `/publish queue`, `/publish approve [item]`, `/publish kill` |
| Reporting | `/report weekly`, `/report monthly`, `/insights` |

Commands are added in the phase where their tool is first needed.

---

## 11. Milestones

| Milestone | Scope | Exit |
|---|---|---|
| M0: Setup | Memory structure, Conductor, Phase 1 agents, Phase 1 skills | Layer 2 stubs and audit files exist |
| M1: Phase 1 complete | Market study, competitor research, link archive, audits, synthesis | G1 passed |
| M2: Positioning | Options, selection | G2 passed |
| M3: Brand v1.0 | Color, type, tone, guidelines, distinctiveness check | G3 passed |
| M4: Digital foundation | Design system, website spec, QR threat model | G4 passed |
| M5: Website launch | Website build, scorecard check, launch | Scorecard critical criteria met |
| M6: Content engine | Social plan, content generator, approval workflow | Quality gate passes a full week |
| M7: Scheduling | Scheduler, publisher, kill switch | Kill switch tested; 60-day approval period starts |
| M8: QR app | Build, security review, tests | Security review and all rejection tests passed |
| M9: Automation and reporting | Pipelines, dashboard, reports | Weekly report delivered for 4 consecutive weeks |
| M10: Ongoing growth | Quarterly audits, optimization | Ongoing |

Timing is not set here. Yasser sets dates at G1.

---

## 12. Risks

| Risk | Impact | Mitigation |
|---|---|---|
| Competitor data is thin or blocked | Weak audit, wrong differentiation | Mark BLOCKED, capture manually where allowed, log in open questions |
| Brand already exists and conflicts with new direction | Rework, confusion | Audit existing identity in P1; decide evolve vs. replace at G2 |
| AI-visibility results change quickly | Stale claims | Date-stamp every test; re-run quarterly |
| Platform API access delayed or denied | Scheduler delayed | Check access early; use approved schedulers as fallback |
| Arabic copy errors or register mismatch | Guest trust loss | Local Arabic review; Local Arabic Insight Gatherer on every key message |
| QR app security failure | Entry fraud, personal data exposure | Threat model before build; independent review; rejection tests |
| Competitor visuals too close to Waves | Weak distinctiveness | ΔE measurement; distinctiveness check at G3 |
| Automation publishes wrong content | Brand or guest harm | 60-day human approval; kill switch; content-type restrictions after |
| Legal or privacy rules for data and imagery | Fines, takedown | Legal review for QR and generated imagery before launch |
| Over-building early | Delay, cost | Phase-gated activation of agents, skills, and tools |

---

## 13. Dependencies and Inputs from Yasser

Required before the relevant phase starts:
- **Before P1:** Waves website URL, social handles and links, Google Business Profile, TripAdvisor, existing brand assets (if any), current pricing and opening hours, analytics access or exports, guest data if available, competitors Yasser considers real threats and any he considers irrelevant.
- **Before P2:** Decision on whether the existing brand is kept or replaced (if one exists).
- **Before P3:** Approval of cultural flags raised by the color review.
- **Before P4:** Booking provider details, payment provider details, domain and hosting access.
- **Before QR track:** Threat model approval, legal review contact, staff roles and access list, entrance device details.
- **Before P5:** Social account access, API access for each platform, names of approvers after the 60-day period.

---

## 13a. Platform, Runtime and Accounts (v1.1)

### Requirements
- **FR-PLT-01:** All agents run as Hermes Agent profiles, each limited to its assigned Layer 2 files.
- **FR-PLT-02:** Project state (Layer 2, Knowledge, History) lives in one shared, git-tracked directory readable by every provider.
- **FR-PLT-03:** T3 Code is the operator console for the build track (design system, website, QR app, agent and skill code), using the Codex and Claude providers. Hermes may be added as a provider if the installed T3 Code build supports it (verify; not assumed).
- **FR-PLT-04:** No workflow depends on T3 Code. Every build task is runnable from the CLI.
- **FR-PLT-05:** Two accounts are supported: ChatGPT (Codex) and Claude. OpenCode is optional and off by default.
- **FR-PLT-06:** Authentication is done by Yasser through each provider's official login. No credentials in prompts, memory, or the repo.
- **FR-PLT-07:** Accounts are not pooled, shared, or proxied. Plan limits and terms are respected. Whether plans allow unattended or scheduled runs is confirmed before automation (P6); otherwise API keys are used with Yasser's spending approval.
- **FR-PLT-08:** Provider routing follows the default table below. Limit or error events pause or queue the task. No silent provider fallback; any switch is allowed only per the table and is logged.
- **FR-PLT-09:** Every task logs provider, date, and outcome. Every important deliverable is cross-reviewed by the provider that did not produce it.
- **FR-PLT-10:** First bots: Conductor, Research, Audit, Content. Others activate by phase.

| Work | Primary | Cross-check |
|---|---|---|
| Strategy, synthesis, positioning, brand voice, EN/AR copy, specs, threat model | Claude | Codex |
| Website, tokens code, QR app, scripts, tests | Codex | Claude (code and security) |
| Research, audits, collection | Either, quota-balanced | Spot-check by the other |
| QR security review | Both plus independent human | Required pre-launch |

### Risks added
| Risk | Mitigation |
|---|---|
| Subscription quota exhausted mid-task | Queue and pause; quota-aware scheduling; log |
| Plans disallow unattended runs | Confirm terms early; API keys with approval if needed |
| T3 Code is early-stage and may break | CLI parity; no gating on it |
| Hermes provider support in T3 Code unverified | Verify in Settings; fall back to native Hermes |
| Credential leakage via prompts or repo | Official logins only; secret scanning on commits |

### Open questions added
- Which Hermes version and host will run the agents (local machine or server)?
- Do the current ChatGPT and Claude plans permit scheduled or unattended use?
- Is the T3 Code connector issue (502) a local server that needs restarting?
- Should OpenCode be enabled later?

---

## 13b. Workflows, Pipelines and Loops (v1.2)

### Requirements
- **FR-WFL-01:** Every pipeline defines per stage: input file, output file, owner, provider, pass criteria, human checkpoint, and failure rule.
- **FR-WFL-02:** Failure rule is stop, log, escalate. No silent retries beyond the stated limit and no silent fallback.
- **FR-WFL-03:** Seven pipelines are defined: research and collection (PL-1), audit (PL-2), brand (PL-3), content (PL-4), build (PL-5), QR app (PL-6), reporting (PL-7). Stage lists are in the master prompt, section 5a.
- **FR-WFL-04:** Seven loops are defined: draft-critique-revise (LP-1), weekly growth (LP-2), competitor watch (LP-3), content learning (LP-4), open-questions burn-down (LP-5), verification (LP-6), incident (LP-7).
- **FR-WFL-05:** LP-1 runs at most 3 rounds, critiques cite written criteria, and unresolved points escalate to Yasser.
- **FR-WFL-06:** LP-2 runs at most 2 experiments per week, each with a metric, baseline, and stop date.
- **FR-WFL-07:** LP-3 runs a weekly light check and a quarterly full re-audit.
- **FR-WFL-08:** LP-4 promotes an insight to Knowledge only after 3 or more consistent dated observations or Yasser's confirmation.
- **FR-WFL-09:** Every loop has an iteration cap, a per-provider quota budget, and a stop condition set before it starts.
- **FR-WFL-10:** Scheduled or unattended loops are read-only until Yasser approves more. None publishes, spends, contacts anyone, or changes a live system.
- **FR-WFL-11:** Every loop run is logged (start, iterations, result, provider) in `08_Automation_Workflows.md`.
- **FR-WFL-12:** Every deliverable passes its success test and a cross-provider review before it is marked done.

### Cadence
| Cadence | Work |
|---|---|
| Daily | Approval queue, scheduled posts check, incident watch |
| Weekly | Growth loop, competitor light check, open-questions review, weekly report |
| Monthly | Monthly report, brand consistency check, Knowledge promotion review |
| Quarterly | Full competitor re-audit, positioning and brand review, tool and quota review |

### Success metrics added
- Loops that end by exit criteria rather than the iteration cap (target set at G4).
- Share of deliverables that pass cross-review on the first round.
- Days from competitor change to Yasser's notification.

### Risks added
| Risk | Mitigation |
|---|---|
| Endless revise loops | Iteration caps, criterion-based critique, escalation |
| Quota burned by loops | Per-loop quota budgets; pause, never drop checks |
| Unattended loop causes harm | Read-only by default; approval for anything more |
| Weekly cadence becomes busywork | LP-2 limit of 2 experiments; monthly cadence review |

---

## 13c. Application Portfolio (v1.3)

Five web and mobile applications on one shared foundation. Details are in the master prompt, section 5b.

| App | Users | Core purpose | Depends on | Phase |
|---|---|---|---|---|
| A1 Design System | Designers, builders | Tokens and components, one source of truth | Brand v1.0 (G3) | P4 |
| A2 Brand Guidelines | Team, partners | Living guidelines generated from brand files | A1, G3 | P4 |
| A3 Marketing and Platform | Guests, marketing staff | Marketing site, booking, ticket issue, admin | A1, A2 | P4 to P5 |
| A4 Mobile App | Entrance staff (guests optional later) | QR scanning and entry control | A3, QR threat model | Separate track |
| A5 Dashboard | Yasser, managers, marketers | Approvals, scorecard, KPIs, QR stats | Data sources, A1 | Minimal in P5, grows in P6 |

### Requirements
- **FR-APP-01:** One monorepo with `/apps`, `/packages/tokens`, `/packages/ui`, `/packages/i18n`, `/packages/auth`, `/packages/data`.
- **FR-APP-02:** Tokens are the only source of visual values. No raw values in apps.
- **FR-APP-03:** English and Arabic with RTL, light and dark parity, and WCAG AA in all apps.
- **FR-APP-04:** One role model (admin, manager, marketer, staff, guest) with least privilege across apps.
- **FR-APP-05 (A1):** Components cover buttons, inputs, cards, navigation, forms, booking flow, ticket and QR display, tables, charts and dialogs, with a documentation site and a change log tied to `brand_version`.
- **FR-APP-06 (A2):** The guidelines site reads tokens and rules from source files, supports versions, offers asset downloads, and has public and private views.
- **FR-APP-07 (A3):** Includes availability, packages, ticket purchase through the existing payment provider, confirmation, and signed QR token issue. A staff admin edits copy and prices. English and Arabic fields are required before publish.
- **FR-APP-08 (A4):** Phase 1 is the staff scanner covering FR-QR-01 to 10. Phase 2, the guest wallet, needs Yasser's approval.
- **FR-APP-09 (A5):** Modules in order: approval queue and calendar with kill switch, competitor scorecard and change feed, KPIs, QR statistics, open questions and decisions. Every metric shows source and date. Write actions are limited to approvals.
- **FR-APP-10:** Every app passes spec approval, acceptance tests, cross-provider review, accessibility, performance and security checks, and a Yasser gate before deploy, with a rollback plan.
- **FR-APP-11:** Security review is mandatory for A3, A4 and A5.
- **FR-APP-12:** The stack is a proposal (React/Next.js, React Native with Expo, shared data service) and is confirmed in the P4 spec.

### Risks added
| Risk | Mitigation |
|---|---|
| Five apps stretch a small team | Strict build order, shared packages, A5 starts minimal |
| Design drift between apps | Tokens as the only source, guidelines generated from them |
| Payment and personal data exposure in A3 | Existing payment provider, data minimization, security review |
| Scope creep into a guest app | Guest wallet is Phase 2 and needs approval |

### Open questions added
- Is the mobile app staff-only at launch, or should guests also get one?
- Which booking and payment provider does A3 integrate with, and does it offer an API?
- Who will edit content in the A3 admin?
- Should A2 be public, private, or both?
- Which data sources feed the A5 dashboard, and which are connected?

---

## 13d. Best-Practice Operating Workflows (v1.4)

Full detail is in the master prompt, section 5c.

### Requirements
- **FR-OPS-01:** Every task follows the session workflow: load, plan, execute, verify, handoff, close.
- **FR-OPS-02:** Every handoff between agents or providers uses the standard handoff note (status, outputs, evidence, open items, next action, do-not-change list). No work starts from chat history.
- **FR-OPS-03:** Shared rules live once in `AGENTS.md` (mirrored to `CLAUDE.md`). Task prompts state goal, constraints, allowed files, forbidden files, acceptance tests, and output format.
- **FR-OPS-04:** All builds follow spec-driven development: FR IDs → spec → tasks → tests first → implement → review → merge → trace.
- **FR-OPS-05:** Git uses protected `main` and `staging`, short-lived feature branches, small single-purpose PRs, and commit messages referencing FR IDs.
- **FR-OPS-06:** Four environments (dev, preview, staging, production) with separate secrets and no production data outside production.
- **FR-OPS-07:** CI blocks merge on: lint and types, tests, token rule, accessibility, performance budget, security scans, EN/AR string completeness, visual regression (A1, A2), and preview smoke test.
- **FR-OPS-08:** Production releases need Yasser's approval on staging, a post-deploy smoke test, and automatic rollback on failure.
- **FR-OPS-09:** Content is produced in a weekly batch, with a logged fast lane for urgent posts that still needs human approval.
- **FR-OPS-10:** Key research facts are triangulated with two independent sources and re-verified before public use.
- **FR-OPS-11:** Provider use is batched, quota-checked before long loops, and free of secrets and personal data. Provider disagreement lowers confidence until a source settles it.
- **FR-OPS-12:** A shared definition of done applies to every deliverable.
- **FR-OPS-13:** A weekly 30-minute operating review covers status, blockers, approvals, KPIs, quota and cost, and decisions.

### Success metrics added
- PR lead time (open to merge) and share of PRs merged with CI green on first run.
- Production rollbacks per month (target: zero after launch stabilization).
- Share of handoffs with complete notes (target 100%).
- Quota and cost used against the monthly budget.

### Risks added
| Risk | Mitigation |
|---|---|
| Process overhead slows a small team | Small PRs, batching, automated CI checks instead of manual review steps |
| Context bloat degrades agent quality | Context discipline rules and handoff notes |
| Rules drift between providers | One `AGENTS.md` mirrored to `CLAUDE.md` |

---

## 14. Open Questions

1. Does Waves already have a logo, palette, or identity in use?
2. Is Yasser the decision-maker for all gates, or is someone else approving?
3. What is N (the number of criteria Waves must lead on)?
4. Which competitor categories are included beyond beach clubs and island day trips (for example: dive centers, spas, restaurants)?
5. Does Hermes have live web access, screenshot capability, and file storage for the archive?
6. Which data tools are connected (SEO, traffic, ad libraries, review platforms)?
7. Which social platforms are active, and does Waves have business accounts with API access?
8. Who approves content after the 60-day period?
9. Is the QR app a launch requirement, or can it follow the website launch?
10. Target dates for each milestone.
