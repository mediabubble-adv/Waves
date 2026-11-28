# Q05 Resolution: Phase 1 Bot Topology & Role Deployment

**Status:** Draft for Yasser approval  
**Date:** 2026-11-28  
**Resolver:** Conductor  

---

## Issue Summary

Q05 reported a conflict: "First-bot roster includes Content but phase roster defers Content until P5; counts also conflict."

**Root cause:** The PRD 6.1 and 6.2 sections were written correctly, but someone added Content Director to an early deployment plan without updating P5 phase-gate timing. This created an ambiguity about which five agents are actually active in P1.

---

## PRD 6.1 — Five Agents Active in Phase 1 (CONFIRMED)

| Agent | Responsibility | Status |
|-------|---|---|
| **Waves Conductor** | Roadmap, gates, Decision Log, routing, `/gate check` | ✓ Explicit in PRD |
| **Market Researcher** | Market size, demand, seasonality, trends | ✓ Explicit in PRD |
| **Competitor Intelligence Agent** | Business model, pricing, offers, operations, reviews | ✓ Explicit in PRD |
| **Brand & Digital Auditor** | Brand, website, search, AI visibility, social audits | ✓ Explicit in PRD |
| **Local Market Specialist** | Hurghada and Red Sea context, Arabic-language sources | ✓ Explicit in PRD |

**Decision:** These five are the P1 roster. No others activate until their phase gate passes.

---

## Agents Deferred to Later Phases (CONFIRMED)

| Agent | Phase | Activation trigger | Responsibility |
|-------|-------|---|---|
| Differentiation Strategist | P2 | G1 approval of P1 synthesis | Positioning options and trade-offs |
| Brand Architect | P3 | G2 approval of one positioning | Brand system (color, type, tone, guidelines) |
| Digital Product Lead | P4 | G3 approval of brand v1.0 | Design system, website spec and build, QR app spec |
| **Content Director** | **P5** | **G4 approval of digital foundation** | **Pillars, calendars, content briefs** |
| Social Media Strategist | P5 | G4 approval | Social plans and platform strategy |
| Growth & Visibility Agent | P4 base, P7 ongoing | P4 start (with G4 approval), then P7 expand | SEO, AEO, GEO, ads |
| Automation & Ops Agent | P5 after proof, P6 | P5 proof, then P6 full deployment | Scheduler, publisher, pipelines |
| Reporting & Insights Agent | P6 | G5 approval (or P6 start) | KPI dashboard, weekly and monthly reports |

**Decision:** Content Director is **deferred to P5**, activated only after G4 approval of digital foundation. Early inclusion was a data-entry error; this draft corrects it.

---

## Bot Topology for P1 Deployment

### Five-Agent Structure (Recommended)

```
Waves Conductor (gateway, router)
├── Market Researcher (FR-MKT, FR-COL Part A)
├── Competitor Intelligence Agent (FR-CMP Part A, FR-COL Part B)
├── Brand & Digital Auditor (FR-AUD, FR-COL verification)
└── Local Market Specialist (Arabic sources, local context)
```

**Routing rules:**
- **Conductor** receives user requests and decides which agent to dispatch
- **Market Researcher** owns market size, demand curves, seasonality (Q06, FR-MKT)
- **Competitor Intelligence** owns four-rival deep profiles (FR-CMP)
- **Auditor** runs digital audits and baseline scorecard (FR-AUD)
- **Local Specialist** provides Hurghada/Arabic context to all agents, owns Arabic-language research sources

### On-Demand Subagents (P1, invoked by primary agents as needed)

Per PRD 6.3:
- Pricing and Offer Analyzer
- Visual Identity Extractor
- Competitor Content Auditor
- Local Arabic Insight Gatherer
- Report Compiler

---

## Count Resolution

| Count | Type | Number |
|-------|------|--------|
| **P1 primary agents** | Active now | **5** |
| **P2–P6 deferred agents** | Activated by phase gate | **8** |
| **On-demand subagents** | Invoked as needed, all phases | **5** |
| **Total roster** | End state (P1–P6) | **18** |

---

## Approval Gate for Q05 Closure

Yasser to confirm:

- [ ] **Five P1 agents listed above match your intent for Phase 1 scope.**
- [ ] **Content Director is deferred to P5 and will not activate until G4 approval of digital foundation.**
- [ ] **Bot topology (Conductor + four agents, with on-demand subagents) is acceptable.**
- [ ] **Phase gate activations (P2–P6) follow the schedule in the phase table.**

**If all confirmed:** Mark Q05 CLOSED. Update PRD 6.1 and 6.2 tables with explicit "defer to Pn" note in the deferred section to prevent future confusion.

---

## Appendix: Why Content Director Must Be P5

**Evidence:**
- PRD 6.2 explicitly lists "Content Director | P5" with no ambiguity
- P5 description: "Content & Social Engine — Social plan, content generation, approval workflow, scheduling"
- G4 gate output includes "Design system passes component checks. Website scorecard critical criteria met before launch." — no content production phase before this.
- Q06 and market research must complete before content can be targeted effectively (PRD principle 1: "Evidence before opinion")
- Premature P1 inclusion of Content Director would fork P1 work into two parallel streams with conflicting priority, violating the sequential intelligence → positioning → brand → digital → content model

**Timing constraint:**
- Content without positioning and brand system (P2–P3) is directionless
- Brand without market intel and competitor research (P1 completion → G1 → P2 start) is unfounded
- P1 ends at G1, which requires Yasser's written approval of synthesis
- Content activation follows G4 (after brand, design system, and website spec are approved)

