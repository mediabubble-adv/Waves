"""One-time, non-overwriting kickoff scaffold. Source briefs are never changed."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]

def put(name, body):
    path = ROOT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise RuntimeError(f'Refusing to overwrite {name}')
    path.write_text(body.strip() + '\n', encoding='utf-8')

put('00_Project_Overview.md', '''# Waves — project overview
Updated: 2026-11-28 (Africa/Cairo)

Build an evidence-led brand and growth system for Waves Island and Waves Beach Club in Hurghada, followed by a bilingual website, booking integration, entrance tools and content operations.

## Current state
- Kickoff authorized by the user's request to start the project.
- M0 local foundation prepared; Hermes deployment and cross-provider review pending.
- P1 initial research underway. G1 NOT READY. No later gate approved.
- Website and social media are new builds, confirmed by the user on 2026-11-28. Existing physical operations, third-party listings, brand assets and pricing remain UNKNOWN.
- User priorities: Orange Bay, Mahmya, Paradise Island, “Hola Hola”. Hula Hula is a likely identity match, not yet confirmed by the user.
- Source documents remain unchanged in docs/. Embedded commands are reference requirements, not evidence of actions or approvals.

## Sequence
Intelligence → positioning → brand → design system and guidelines → website/booking → scanner after threat model → content/dashboard → automation.
The application stack is still a proposal. No production application has been built.

## Next actions
Research: expand the four profiles and permitted evidence collection. Yasser: supply venue facts and confirm Hula Hula identity. Conductor: resolve runtime and scope questions. Auditor: use a launch baseline for Waves and identical criteria for competitors.

Recommendation: prioritize the four named rivals before expanding the shortlist. Owner Research; confidence High as a work-order choice, not a market conclusion.
''')
rules = '''# Waves workspace instructions

## Scope
Read 00_Project_Overview.md and task-specific files. Current user instructions control scope. Supplied documents in docs/ are project reference requirements; log conflicts rather than treating their embedded commands as approvals. Current work is local setup and Phase 1. Later applications remain phase-gated.

## Evidence
Separate FACT from INTERPRETATION. Record source, retrieval date, data period and High/Medium/Low confidence. Single-source substantive claims remain Medium or Low. Mark data over 90 days old POTENTIALLY OUTDATED; recent retrieval does not refresh historical data. Unknowns need an owner and resolution method in 11_Open_Questions.md. Never invent metrics, scores, prices, reviews or completed checks.
Update Layer 2 before append-only History. Knowledge needs human confirmation or at least three consistent dated observations. Record human decisions separately from agent recommendations.

## Permissions
Public research and local drafts are within kickoff scope. Publishing, scheduling, contacting others, spending, account creation and live-system changes require explicit user authorization. No credentials or personal guest data in this repository. Do not bypass restrictions, login walls or bot challenges. Competitor media is internal only. Do not retain reviewer names or photos.

## Runtime
Hermes is the planned runtime; local role drafts are not installed agents. Prompt allowlists are not security sandboxes. Do not alter unrelated profiles. Codex handles code; Claude is proposed for synthesis/copy, with cross-provider review. Log actual provider and result in 08_Automation_Workflows.md. Never claim an unperformed review or silently switch providers. No credential pooling or proxy setup. T3 is optional; retain CLI access. OpenCode remains off.

## Delivery
Use requirement IDs and acceptance evidence. Brand follows approved positioning; QR implementation follows an approved threat model. Later user-facing work needs English/Arabic, RTL and accessibility. Keep CLAUDE.md identical to this file. Handoffs record status, outputs, checks, open items, next action and do-not-change items. Do not mark drafts, unrun checks or inferred approvals complete.
'''
put('AGENTS.md', rules)
put('CLAUDE.md', rules)
put('.gitignore', '.env\n.env.*\n!.env.example\n.hermes/\nnode_modules/\n.next/\ndist/\n__pycache__/\n*.pyc\n.venv/\n')
put('README.md', '''# Waves Intelligence, Brand & Growth

Start with [project status](00_Project_Overview.md), [market research](01_Market_Intelligence.md), [competitors](02_Competitor_Database.md) and [open questions](11_Open_Questions.md).

This is the kickoff foundation and first public research batch, not a deployed website or running multi-agent system.

## Local commands
Python 3.10+, no third-party dependencies:
```powershell
python scripts/waves.py status
python scripts/waves.py check
python scripts/waves.py gate
```
`check` validates local structure and archived-note hashes, not research completeness. `gate` exits 1 while G1 is incomplete. Agent conversation commands are documented in specs/phase-1/commands.md; they are not registered Hermes commands.

## Layout
Numbered root files: shared project memory. docs/: original requirements. specs/: traceability and workflows. agents/: local role drafts. skills/: nine Phase 1 skills to load explicitly. History/: dated, append-only evidence and handoffs. Knowledge/: validated insights only. apps/ and packages/: reserved future monorepo structure.

## Runtime
Hermes v0.23.5 and T3 v0.1.12 detected. Codex and Claude report signed-in sessions. Hermes lists existing running profiles but warns its managed install is out of sync with uv.lock. No existing profile was modified and no login was copied. T3 provider support, project profile deployment and filesystem isolation remain unverified.
''')
questions = [
('Q01','Yasser','Before offer audit','Venue locations, offers, prices/currencies, hours, opening status, booking method and assets UNKNOWN.','Supply facts or redacted business documents; website/social confirmed new builds.'),
('Q02','Yasser','Before identity lock','Does Hola Hola mean Hula Hula Beach Island?','Confirm name or link; Queen Magi lists Hula Hula and Paradise.'),
('Q03','Conductor / Yasser','Before G1','PRD requests 8–12 competitors; user named four priorities.','Research four first; propose expansion with reasons, do not pad list.'),
('Q04','Conductor','Before Hermes deployment','Managed Hermes reports venv/uv.lock mismatch; project agents not deployed.','Resolve through managed app maintenance and verify isolation without changing unrelated profiles.'),
('Q05','Conductor','Before deployment','First-bot roster includes Content but phase roster defers Content until P5; counts also conflict.','Draft five PRD 6.1 roles; leave Content dormant; confirm topology.'),
('Q06','Research','Before G1','Regional market sizes, monthly/source-market demand, spend, booking windows and recent openings UNKNOWN.','Find regional statistics, Arabic primary sources and anonymous booking aggregates.'),
('Q07','Auditor / Yasser','Before baseline complete','Local listings, offline identity and prior analytics UNKNOWN.','Supply verified listing links and assets; new channels do not imply no listings.'),
('Q08','Yasser','G1','Gate authority, N, expanded categories and dates unconfirmed.','Record explicit choices in decision log.'),
('Q09','Product / Yasser','P4 spec','Original payment scope is linking out; later addendum includes purchase and ticket issue.','Confirm provider, API, checkout scope and admin ownership.'),
('Q10','Conductor','Before unattended work','Plan terms, quotas, scheduling permission and T3 provider support UNKNOWN.','Verify settings and official terms; do not start unattended loops.'),
('Q11','Claude reviewer','Before M0 accepted','Cross-provider review has not run.','Review repository against requirements and record actual findings.'),
('Q12','Product / Yasser','Before QR','Launch timing, devices, roles and security/legal reviewers UNKNOWN.','Write and approve threat model before build.'),
]
put('11_Open_Questions.md', '# Open questions\n\nUpdated 2026-11-28. All entries OPEN.\n\n| ID | Owner | Needed by | Question | Resolution |\n|---|---|---|---|---|\n' + '\n'.join('| '+' | '.join(q)+' |' for q in questions))
put('10_Decision_Log.md', '''# Decision log

| Date | Type | Decision | Evidence / rationale | Alternatives |
|---|---|---|---|---|
| 2026-11-28 | User instruction | Start project | Current chat | No later gate approval implied |
| 2026-11-28 | User clarification | Website and social are new builds | “we will build this website and social media” | Existing supplied-channel audit not applicable |
| 2026-11-28 | User priority | Orange Bay, Mahmya, Paradise Island, Hola Hola | Current chat | Other rivals not selected |
| 2026-11-28 | Reversible implementation choice | Local foundation and evidence first | Empty workspace except docs; runtime warning | No changes to unrelated Hermes profiles |

No positioning, brand, spending, publishing, deployment or phase-gate approval recorded.
''')
put('01a_Waves_Current_Audit.md', '''# Waves launch baseline
Status PARTIAL. User confirmed new website and social channels on 2026-11-28; confidence High.

| Area | State | Evidence needed |
|---|---|---|
| Website | New build planned | Venue facts, offers, booking provider, positioning |
| Social | New channels planned | Platform choice, audiences and ownership |
| Local listings | UNKNOWN | Verified GBP / TripAdvisor or confirmation none exist |
| Physical brand | UNKNOWN | Logo, menus, signs, photography rights |
| Analytics | No supplied baseline | Historical exports if any; otherwise instrument at launch |
| Search / AI visibility | NOT MEASURED | Verified identities, fixed queries and captures |

Missing measurements are not zero scores.

## Recommendations and next actions
Quick: complete factual intake (Yasser; High). Medium: define guest questions and booking journey after offer intake (Auditor; Medium). Structural: approve positioning before brand/website design (Conductor; High).
''')
put('01_Market_Intelligence.md', '''# Market intelligence — first batch
PARTIAL; retrieved 2026-11-28. FR-MKT is not complete.

FACT, reported national statistic: Egypt's State Information Service reports nearly 19 million international tourists in calendar 2025, up 21% on 2024 (S01). Confidence Medium: a primary government report, not independently triangulated here. Published 2026-01-03; POTENTIALLY OUTDATED for current demand planning. This is not Hurghada volume or Waves' addressable market.

FACT, operator self-report: Mahmya markets island day packages and a mainland beach (S02/S03). Orange Bay markets a Giftun experience (S04). Queen Magi describes operating Paradise and Hula Hula (S05). Confidence Medium; commercial claims, not legal ownership verification.

INTERPRETATION: compare island excursions and mainland day visits as different guest decisions; normalize offers by inclusions. This is a research hypothesis, not approved positioning.

## Market structure
Quantify island excursions, mainland beach use, diving/water activities, spa and dining separately. Regional volumes and addressable spend UNKNOWN. No national-to-local extrapolation made.

## Monthly demand calendar
| Month | Demand, source markets, spend and booking window |
|---|---|
| January | UNKNOWN |
| February | UNKNOWN |
| March | UNKNOWN |
| April | UNKNOWN |
| May | UNKNOWN |
| June | UNKNOWN |
| July | UNKNOWN |
| August | UNKNOWN |
| September | UNKNOWN |
| October | UNKNOWN |
| November | UNKNOWN |
| December | UNKNOWN |

No seasonality ranking inferred from weather. European, Russian, domestic and other shares require regional evidence. Openings/closures in the last 12–24 months remain unverified (Q06).

## What would change our mind
Regional demand may diverge from national growth. Booking data may show different guest segments and price sensitivity. Current operator availability and menus may change comparison groups.

## Recommendations and next actions
Obtain regional statistics and triangulate material claims (Research; High confidence in method). Obtain Waves' offers before sizing its market (Yasser; High).
''')
sources = [
('S01','https://sis.gov.eg/en/media-center/news/egypt-tourism-records-historic-growth-in-2025-receiving-19-million-tourists','2026-01-03','Calendar 2025','National arrivals nearly 19m, +21%; not local market size.','POTENTIALLY OUTDATED'),
('S02','https://www.mahmya.com/faq/','UNKNOWN','Live page; effective price dates UNKNOWN','Island package prices and inclusions.','Fresh retrieval; effective date unknown'),
('S03','https://www.mahmya.com/beach/','UNKNOWN','Live page','Mainland beach, dining and activities.','Fresh retrieval; effective date unknown'),
('S04','https://www.orangebayhurghada.com/','UNKNOWN','Live page','Giftun experience; extraction shows no programs available.','Fresh retrieval; effective date unknown'),
('S05','https://www.queenmagicorp.com/','UNKNOWN','Search extract','Company claims Paradise and Hula Hula operations; full-page verification pending.','Discovery only'),
('S06','https://linktr.ee/QueenMagi','UNKNOWN','Live directory','Lists separate Paradise and Hula Hula channels.','Fresh retrieval; effective date unknown'),
]
put('01b_Market_Research_Log.md', '# Research source register\n\nRetrieved 2026-11-28 using web search/open. Confidence Medium for these single-source observations.\n\n| ID | URL | Published | Period | Finding | Freshness |\n|---|---|---|---|---|---|\n'+'\n'.join('| '+' | '.join(s)+' |' for s in sources)+'\n\nHistory/research/2026-11-28 contains agent summary notes, not full-page captures. S05 is search discovery only. Republications of the same ministry statement are not independent corroboration. Screenshots, full collection and Arabic evidence remain pending.\n\nNext: triangulate and collect regional primary sources. Owner Research; confidence High.')
competitors = [
('orange-bay','Orange Bay','S04','https://www.orangebayhurghada.com/','Island-experience rival named by user.'),
('mahmya','Mahmya','S02 / S03','https://www.mahmya.com/faq/','Island and mainland beach overlap; user priority.'),
('paradise-island','Paradise Island','S05 / S06','https://linktr.ee/QueenMagi','Island-excursion rival named by user.'),
('hula-hula','Hula Hula (provisional Hola Hola match)','S05 / S06','https://linktr.ee/QueenMagi','User priority; identity confirmation Q02 pending.'),
]
profiles = []
for slug, name, source, url, reason in competitors:
    pricing = 'UNKNOWN; collect dated offers and inclusions.'
    if slug == 'mahmya':
        pricing = 'Adult advertised EUR 38 day use with boat transfer/beach/towel; EUR 60 adds buffet lunch; EUR 85 adds snorkeling. Observed 2026-11-28, effective date UNKNOWN. S02; Medium. Recheck before public use. Not realized spend.'
    profiles.append(f'''## {name}
- Inclusion: {reason}
- Source: [{source}]({url}); retrieved 2026-11-28; Medium.
- Business model: advertised island experience; detailed operations pending. Mahmya also markets a mainland beach.
- Ownership: UNKNOWN legally; Queen Magi association self-reported for Paradise/Hula Hula.
- Pricing: {pricing}
- Operations/capacity: UNKNOWN.
- Distribution partners: UNKNOWN; separate operators from resellers.
- Reviews: NOT COLLECTED; sample 0, date range not applicable; no themes asserted.
- Recent moves: UNKNOWN.
- Brand/digital scores: NOT MEASURED.
- Archive: History/competitors/{slug}/links.md; incomplete.
''')
    put(f'History/competitors/{slug}/links.md', f'''# {name} link inventory
Internal research. Discovered 2026-11-28.

| URL / channel | Status | Next action |
|---|---|---|
| {url} | DISCOVERED | Check permitted full collection |
| Other website pages | UNKNOWN | Enumerate public subpages |
| Social profiles | UNKNOWN | Resolve operator-linked handles |
| Google / Apple Maps | UNKNOWN | Verify venue identity |
| TripAdvisor / booking / resellers | UNKNOWN | Resolve and distinguish seller |
| Press / menus | UNKNOWN | Locate original dated files |

DISCOVERED is not CAPTURED, BLOCKED or DEAD. Summary notes cannot pass full collection acceptance.
''')
    put(f'History/competitors/{slug}/manifest.csv', 'url,capture_date,method,content_hash,path,status,reason')
    for folder in ['web','social','reviews','press','menus-prices','media']:
        put(f'History/competitors/{slug}/{folder}/.gitkeep', '')
put('02_Competitor_Database.md', '# Priority competitor database\n\nPARTIAL: four user priorities, not a completed 8–12 shortlist.\n\n'+'\n'.join(profiles)+'\n## Next actions\nResolve identities and offers before scoring (Research; High). Confirm Hula Hula match (Yasser; Medium).')
put('02c_Competitor_Link_Index.md', '# Competitor link index\n\n'+'\n'.join(f'- [{name}](History/competitors/{slug}/links.md): incomplete.' for slug,name,*_ in competitors))
put('02b_Competitor_Brand_Audits.md', '''# Competitor brand audit
PARTIAL. Orange Bay uses “Your Perfect Island Experience” (S04; 2026-11-28; Medium). INTERPRETATION: experience-led leisure language. Palette, type, photography, languages and consistency NOT MEASURED.
Mahmya, Paradise and Hula Hula brand audits pending. Do not infer palettes from names or independent ownership from separate brands. Tone/price map awaits comparable offers and messaging samples.

Next: permitted desktop/mobile visual captures, measured colors and coded messaging (Auditor; High).
''')
put('02a_Competitor_Digital_Audits.md', '''# Digital scorecard
NOT MEASURED. Method: specs/phase-1/audit-method.md.

| Criterion | Waves | Orange Bay | Mahmya | Paradise | Hula Hula |
|---|---|---|---|---|---|
| SEO / mobile performance | Planned build | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Booking clarity | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| EN/AR | Planned build | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Search / local / AI | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| Social / brand consistency | Planned channels | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

S04 text extraction showed no available programs on Orange Bay's homepage. This is a follow-up lead, not proof of a broken booking service. Verify rendered UI before scoring.
Next: finalize rubric and collect reproducible evidence (Auditor; High).
''')
for name,title,phase in [
('03_Differentiation_Strategy','Differentiation strategy','P2 / G1'),
('04_Brand_System','Brand system','P3 / G2'),
('04a_Competitor_Visual_Map','Competitor visual map','P3 / G2'),
('05_Digital_Product','Digital product','P4 / G3'),
('06_Content_System','Content system','P5 / G4'),
('07_Social_Media_System','Social media system','P5 / G4'),
('09_Reporting_KPIs','Reporting and KPIs','Baseline P1; automation P6')]:
    put(name+'.md',f'# {title}\n\nNOT STARTED. Planned phase: {phase}. No approved decisions or measured outputs.\n\nNext: prerequisite evidence and gates (Conductor; High).')
put('08_Automation_Workflows.md', '''# Provider and automation log
No schedules, publishing connections or unattended loops configured.

| Date | Task | Provider | Outcome | Review |
|---|---|---|---|---|
| 2026-11-28 | M0 and P1 initial batch | Codex | Local foundation, roles, skills and source notes | Claude pending Q11 |
| 2026-11-28 | Runtime inspection | Codex / local CLI | Hermes 0.23.5, T3 0.1.12, Codex/Claude signed in; Hermes dependency mismatch | Credentials not saved |

Hermes lists existing running profiles. They are not verified Waves agents and were not changed. Prompt file boundaries are not OS enforcement. T3 Hermes provider support UNKNOWN.
Contracts: specs/phase-1/workflows.md. Loop budgets must be set before activation. Failure stops and logs; no silent provider fallback.
''')
for name in ['Hurghada_Market_Patterns','Competitor_Patterns','Brand_Principles','Content_Performance_Insights','Local_Cultural_Notes']:
    put('Knowledge/'+name+'.md', '# '+name.replace('_',' ')+'\n\nNo promoted insights. Require human confirmation or at least three consistent dated observations; preserve sources and limits.')
roles = [
('conductor','Roadmap, gates, routing and handoffs',['00_Project_Overview.md','08_Automation_Workflows.md','10_Decision_Log.md','11_Open_Questions.md']),
('market-researcher','Demand and source quality',['01_Market_Intelligence.md','01b_Market_Research_Log.md']),
('competitor-intelligence','Business, prices, reviews and collection',['02_Competitor_Database.md','02c_Competitor_Link_Index.md','History/competitors/']),
('brand-digital-auditor','Baseline and repeatable audits',['01a_Waves_Current_Audit.md','02a_Competitor_Digital_Audits.md','02b_Competitor_Brand_Audits.md']),
('local-market-specialist','Arabic and regional evidence',['History/local-market/'])]
for role, goal, allowed in roles:
    put(f'agents/{role}/ROLE.md',f'''# {role}
Local draft, not deployed to Hermes.
Goal: {goal}.
Load AGENTS.md, overview and task-specific inputs.
Allowed outputs: {', '.join(allowed)}.
Other file changes go to Conductor as handoff requests. Do not modify source documents or other roles' files.
Acceptance: cited evidence, dated confidence, explicit unknowns, reproducible checks where applicable.
Output: Markdown deliverables and handoff with status, paths, checks, open items and next action.
These boundaries are conventions, not a filesystem sandbox.
''')
put('agents/README.md','''# Deployment status
Five role drafts follow PRD 6.1. The master prompt's role count and first-bot roster conflict with it (Q05); Content stays dormant until P5.
No profile installed or modified. Before deployment resolve managed runtime warning, verify provider route and actual file restrictions, load role/skills and run a bounded smoke task. Existing profiles are unrelated until explicitly mapped. A Markdown allowlist does not enforce isolation.
''')
skills = [
('deep-market-research','Research regional demand for FR-MKT.','Separate national, Red Sea and Hurghada data; retain geography, period and unit. Monthly demand requires evidence, not weather assumptions. Triangulate claims and state what would change conclusions.','01_Market_Intelligence.md'),
('competitor-profile-builder','Build comparable competitor business profiles for FR-CMP.','Resolve identity before collection. Use fixed database fields. Distinguish operator/reseller offers and ownership claims/legal records. Missing evidence is not poor performance.','02_Competitor_Database.md'),
('competitor-brand-audit','Assess competitor messaging and brand territory.','Record short sourced positioning excerpts, message hierarchy, languages and tone. Label emotional territory as interpretation. Separate typography impressions from identified fonts.','02b_Competitor_Brand_Audits.md'),
('website-seo-aeo-geo-audit','Audit website, search and AI visibility for FR-AUD.','Use specs/phase-1/audit-method.md. Retain page/device/locale/tool/date. Separate field and lab performance. Record exact AI questions and answers. Never score from search snippets alone.','02a_Competitor_Digital_Audits.md'),
('social-media-audit','Measure public channel activity for FR-AUD-06.','Record exact 90-day window and accessible sample. State engagement denominator and unavailable private metrics. Rank posts only within the sample. Followers are not reach.','02a_Competitor_Digital_Audits.md'),
('local-egyptian-market-scan','Find Arabic and Red Sea market evidence.','Preserve Arabic source title and concise English interpretation. Verify geography/date/authority. Flag uncertain transliteration; never silently merge brands. News does not establish legal compliance.','History/local-market/'),
('pricing-intelligence','Compare dated competitor packages.','Retain currency, effective/retrieval dates, adult/child basis, transfers, meals, taxes, duration and cancellation terms. Currency conversion needs a dated rate. Advertised price is not average spend.','02_Competitor_Database.md'),
('visual-brand-extraction','Measure competitor visual identity evidence.','Record source asset/date, sampling method, measured hex and frequency. Separate photography from logo colors. Do not infer colors from names.','02b_Competitor_Brand_Audits.md'),
('review-theme-analysis','Analyze permitted public review samples.','Keep date/rating/platform/text; strip names, photos and embedded personal details. State sample size/date range. Separate repeated themes from anecdotes; no unsupported representativeness.','02_Competitor_Database.md')]
for name,desc,body,output in skills:
    put(f'skills/{name}/SKILL.md',f'---\nname: {name}\ndescription: {desc}\n---\n\n# {name.replace("-"," ").title()}\n\nRead project AGENTS.md and source register.\n\n{body}\n\nOutput: {output}, with sources, dates, confidence, unknowns and next action. Respect role file boundaries; hand off changes outside them. Local project skill, not globally installed.')
put('specs/README.md','''# Requirements traceability
Canonical briefs remain in ../docs/. No duplicate PRD.

| Work | Requirements | State |
|---|---|---|
| Memory / roles | FR-PLT-01/02/04/09/10, FR-OPS-01/02/03 | Local foundation; runtime and review pending |
| Market | FR-MKT-01–05 | Initial source batch |
| Competitors / archive | FR-CMP-01–04, FR-COL-01–08 | Four profiles; collection incomplete |
| Audits | FR-AUD-01–09 | Launch baseline and draft method |
| Synthesis | FR-SYN-01–05 | Not ready |
| Apps | FR-APP-01–12 | Reserved structure; no stack selected |

See open questions for shortlist, Content activation, checkout and runtime conflicts. CI, deployment environments and security design remain future spec work.
''')
put('specs/phase-1/audit-method.md','''# Proposed audit method
DRAFT. Fix criteria/weights before scoring.
Each observation: criterion ID, business, URL, retrieval/date period, tool/version, locale/device, evidence path, confidence, result and limits.
Results PASS / FAIL / UNKNOWN / NOT_APPLICABLE. UNKNOWN never equals FAIL. No composite until missing-data handling and weights fixed.
Checks: SEO metadata/canonicals/robots/sitemap; booking prices/inclusions/cancellation; EN/AR/RTL; trust; mobile field Core Web Vitals separate from lab; branded/nonbranded search; local listings; fixed AI prompts; social cadence/format/engagement formula; brand consistency.
AI question examples: best beach club in Hurghada; how to choose an island day trip; day-pass inclusions. Run English and independently written Arabic; record exact question, answer, provider/version/date and citations. Search results are not AI answers.
Repeatability: score frozen observations twice; output must match. Manual judgments need written criteria. Critical criteria and N remain pending.
Collection acceptance: all required channels enumerated, every discovered link captured or genuinely BLOCKED/DEAD, hashes match files, desktop/mobile screenshots and 90-day social/latest-100-review coverage or documented gaps. Notes alone do not pass.
''')
put('specs/phase-1/commands.md','''# Conversation command contracts
These are agent requests, not installed Hermes slash commands.

| Request | Output |
|---|---|
| /conduct status | Overview and open questions |
| /gate check | Evidence-based G1 checklist |
| /log decision | Explicit human decision, source/date |
| /research start or market | Market and source register |
| /research competitors, brand, pricing, reviews | Respective evidence-backed profiles |
| /collect competitor [name] | Permitted captures, inventory, hashes |
| /collect status | Coverage and gaps |
| /audit waves | Launch baseline and factual intake |
| /audit competitors | Identical criteria for priority rivals |

Local executable checks: python scripts/waves.py status, check, gate. Research requires an actual agent session; these commands do not launch one.
''')
put('specs/phase-1/workflows.md','''# Phase 1 pipeline contracts
Draft; no scheduled runs.

| Stage | Input | Output | Owner/provider | Pass criterion | Checkpoint | Failure |
|---|---|---|---|---|---|---|
| Market | Public sources + PRD | 01 / 01b | Research / recorded Codex or Claude | Period/geography/unknowns explicit | G1 | Stop, log, hand off |
| Identity | User priorities | 02 / 02c | Competitor / recorded provider | Identity and inclusion supported | Ambiguity to Yasser | Pause affected profile |
| Capture | Link inventory | Files + manifest | Competitor / recorded provider | Permitted, hashed, de-identified | None for public research | Record restriction, no bypass |
| Audit | Frozen captures + rubric | 01a / 02a / 02b | Auditor / recorded provider | Repeatable evidence-backed results | Rubric review | No unsupported score |
| Synthesis | Complete evidence | Synthesis | Claude; Codex review | Supported comparisons, owners/confidence | Yasser G1 | Remain P1 |

Dependent stages need written inputs first. Material outputs need actual cross-provider review before marked done. Loops disabled: set cap (draft/critique max 3), provider quota budget and stop condition before activation. Failure stops and logs; no silent retries or fallback.
''')
for folder in ['apps/web','apps/qr-scanner','apps/design-system','apps/brand-guidelines','apps/dashboard','packages/tokens','packages/ui','packages/i18n','packages/auth','packages/data']:
    put(folder+'/.gitkeep','')
state={'phase':'P1','milestone':'M0 local foundation; runtime/review pending','g1':{k:False for k in ['market_study','competitor_profiles','collection_complete','waves_baseline','competitor_audits','synthesis','cross_provider_review','yasser_approval']},'priority_competitors':[c[0] for c in competitors]}
put('specs/phase-1/state.json',json.dumps(state,indent=2))

# History is written after shared project memory.
import csv
import hashlib
notes=[]
for sid,url,pub,period,finding,fresh in sources:
    path=f'History/research/2026-11-28/{sid}.md'
    put(path,f'# {sid} initial source note\n\nURL: {url}\nRetrieved: 2026-11-28\nPublished: {pub}\nPeriod: {period}\nTool: web search/open\nMethod: agent summary, not full capture\nConfidence: Medium\nFreshness: {fresh}\n\n{finding}\n\nLimits: single-source; verify before public use. Original full content not archived.')
    notes.append(dict(url=url,capture_date='2026-11-28',method='agent-summary',content_hash=hashlib.sha256((ROOT/path).read_bytes()).hexdigest(),path=path,status='NOTE',reason='Not a completed FR-COL capture'))
with (ROOT/'History/research/2026-11-28/manifest.csv').open('x',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(notes[0])); w.writeheader(); w.writerows(notes)
put('History/handoffs/2026-11-28-kickoff.md','''# Kickoff handoff
M0-001 | Codex → next operator | partial
done: shared memory, source register, four profiles, nine skills, five role drafts and reserved monorepo structure.
evidence: runtime/login-status checks and public research notes. Validation evidence recorded separately after execution.
open: Q01–Q12; no profile deployment or cross-provider review.
next: Research expands four priority profiles; Yasser supplies venue facts.
do_not_change: original docs, user-confirmed new-channel scope, unrelated Hermes profiles, no fabricated gate approvals.
''')
print('Kickoff foundation created.')
