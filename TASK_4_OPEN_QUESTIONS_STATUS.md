# TASK 4: OPEN QUESTIONS STATUS — Q07 to Q12

**Status Report:** 2026-11-28  
**Items pending Yasser decision:** 5 open items  
**Items ready to work:** Q10 (can be verified before unattended work)  

---

## OPEN QUESTIONS: Detailed Status

| Q | Topic | Owner | Deadline | Status | Action | Blocker? |
|---|-------|-------|----------|--------|--------|----------|
| **Q07** | Local listings + offline identity + analytics | Auditor / Yasser | Before baseline complete | ⏳ PENDING | Yasser to supply verified listing URLs + current assets | No — this is P2 baseline work |
| **Q08** | G1 gate authority + N + categories + dates | Yasser | G1 (2026-12-16) | ⏳ PENDING | Yasser to record explicit choices (approval authority, N value, expanded categories, dates) | Yes — gates Phase 2 |
| **Q09** | Payment provider + API + checkout scope + admin | Product / Yasser | P4 spec (Phase 4) | ⏳ PENDING | Confirm payment provider, API choice, checkout scope, admin ownership | No — this is P4 future |
| **Q10** | Unattended loop settings + T3 provider support | Conductor | Before unattended work | ⏳ PENDING | Verify Hermes plan terms, quotas, scheduling permissions, T3 support availability | **YES** — if deploying bots as unattended agents |
| **Q12** | QR security + threat model + devices + legal | Product / Yasser | Before QR build (Phase 7) | ⏳ PENDING | Write and approve threat model (launch timing, devices, roles, security/legal reviewers) | No — this is P7 future |

---

## Detailed Analysis

### Q07: Local Listings + Offline Identity + Analytics

**What's needed:**
- Verified TripAdvisor, Google Maps, GetYourGuide listing URLs for Waves Beach & Waves Island
- Current brand assets (logos, photography, existing collateral)
- Any existing analytics or booking data (baseline metrics)

**Why it matters:**
- G1 baseline for brand audit + competitive positioning
- Needed before P2 (Differentiation) can run market comparison

**Who owns it:** Yasser (supply URLs + assets) + Auditor (verify + analyze)

**Risk if delayed:** 
- Low impact (doesn't block Phase 1 research completion)
- Affects Phase 2 start date (baseline audit deferred)

**Action:** 
- [ ] Yasser: Provide listing URLs in next sync
- [ ] Auditor: Verify listings exist, capture current state (Day 10–11 during review corpus work)

**Timeline:** Can gather during Week 2 review corpus work (no impact to Phase 1)

---

### Q08: G1 Gate Authority + N + Categories + Dates ⚠️ **GATES PHASE 2**

**What's needed:**
Explicit Yasser decision on:

1. **Gate Authority:** Who approves Phase 1 completion?
   - Yasser alone?
   - Yasser + Board?
   - Yasser + specific reviewers?

2. **"N" Value:** How many market data points are needed for confidence?
   - Current research targets ~20 data points (seasonality, booking windows, source markets, pricing)
   - Is 20 sufficient or do you want 30+?

3. **Expanded Categories:** PRD 7.1 mentions "expanded categories"; what are they?
   - Add "day-trip insurance" category?
   - Add "transport packages" category?
   - Or use current 4-category model (day pass, island tour, group, corporate)?

4. **Phase 2–7 Dates:** When do you want Phase 2 to START?
   - Option A: Immediately after G1 (2026-12-23)
   - Option B: Deferred to Q1 2027 (after holiday)
   - Option C: Rolling (start P2 as Phase 1 data arrives)

**Why it matters:**
- G1 approval checklist (Day 12 synthesis needs explicit success criteria)
- Phase 2 timeline depends on this

**Who owns it:** Yasser (decision maker)

**Risk if delayed:** 
- **HIGH** — Q06 synthesis (Day 12) can't be signed off without clear gate definition
- Blocks G1 approval (2026-12-16)

**Action:** 
- [ ] **TODAY or tomorrow:** Yasser confirms all 4 items above
- [ ] Record decisions in Decision Log (10_Decision_Log.md)
- [ ] Update Q06 success criteria

**Suggested defaults (if you agree):**
- Gate Authority: Yasser sole approval (notify Board post-completion)
- N value: 20 data points (current research target)
- Categories: Keep current 4-category model (simplify Phase 1; expand in P2)
- Phase 2 start: 2026-12-23 (or 2027-01-06 if post-holiday preferred)

---

### Q09: Payment Provider + API + Checkout Scope

**What's needed:**
- Confirm payment provider (Stripe, PayPal, local Egyptian provider, etc.)
- Confirm API integration scope (simple payment links vs. full e-commerce)
- Confirm checkout scope (Waves handles or third-party)
- Confirm admin ownership (who manages billing + reconciliation?)

**Why it matters:**
- Phase 4 (Digital Product Lead) can't start payment build without this

**Who owns it:** Product Lead (with Yasser decision authority)

**Risk if delayed:**
- **LOW** — this is Phase 4 work (not blocking Phase 1 or Phase 2)
- Affects P4 start date if provider needs setup time

**Action:**
- [ ] Yasser: Confirm preferred payment provider + constraints
- [ ] Product: Document provider choice + API scope in P4 spec
- [ ] Can defer until P3 completion (not critical for Phase 1)

**Timeline:** Decision needed by P4 start (estimated Q1 2027), not critical now

---

### Q10: Unattended Loop Settings + T3 Provider Support ⚠️ **VERIFY BEFORE DEPLOYMENT**

**What's needed:**
- Confirm Hermes plan terms (quotas, rate limits, concurrent agent limits)
- Confirm scheduling permissions (can bots run 24/7 vs. business hours only?)
- Confirm T3 provider support availability (is paid support needed?)
- Verify "do not start unattended loops" constraint (from AGENTS.md 60-day moratorium)

**Why it matters:**
- Conductor will deploy 5 P1 agents in Hermes in Phase 1
- Agents MUST NOT run autonomous loops without explicit approval
- Need to understand Hermes quotas before scaling

**Who owns it:** Conductor (Hermes deployment) + Yasser (approval authority)

**Risk if delayed:**
- **MEDIUM** — doesn't block Phase 1 research completion
- Could block Hermes deployment if quotas are exceeded
- Needed before P5/P6 (when Automation & Ops Agent joins)

**Action:**
- [ ] Conductor: Check AGENTS.md for unattended loop restriction (60-day moratorium mentioned)
- [ ] Conductor: Verify current Hermes plan (quota, rate limits, concurrent agents)
- [ ] Yasser: Confirm whether paid T3 support upgrade is authorized
- [ ] Record decisions before Hermes deployment (target: before P1 agent activation)

**Timeline:** 
- Check AGENTS.md now (reference available)
- Verify Hermes plan this week (before Week 2 analysis work loads quota)
- Deploy when confirmed (no blockers expected)

**Key constraint from AGENTS.md:**
> "No credential pooling or proxy setup. T3 is optional; retain CLI access. OpenCode remains off."

Interpretation: T3 support is optional; keep standard CLI access; no unattended automations without explicit approval.

---

### Q12: QR Security + Threat Model + Devices + Legal ⚠️ **BEFORE QR BUILD**

**What's needed:**
- Security threat model (attack surface, data flow, risk assessment)
- Device requirements (iOS, Android, web, kiosk?)
- Launch timing (when to activate QR?)
- Roles & permissions (who can scan? who can administer?)
- Legal review scope (privacy, terms, compliance with Egyptian law?)

**Why it matters:**
- Phase 7 (QR implementation) can't start without approved threat model
- Security/legal requirements drive implementation approach

**Who owns it:** Product Lead (threat model author) + Yasser (security/legal approval)

**Risk if delayed:**
- **LOW** — this is Phase 7 work (far future, 2027)
- Doesn't affect Phase 1–6
- Best to defer until P5/P6 completion (security/legal review in P6)

**Action:**
- [ ] Can defer to Phase 6 (when legal review scheduled)
- [ ] Product: Draft threat model once Phase 1 security baseline established
- [ ] Yasser: Schedule legal review (Q1 2027 planning)

**Timeline:** Decision needed by P7 start (Q2 2027), not critical for Phase 1

---

## Summary: What You Need to Decide TODAY/TOMORROW

**Critical (blocks current work):**
- ✅ **Q08:** Gate authority + N + categories + Phase 2 dates → Decide TODAY

**Can be verified this week (no blocker, but good to confirm):**
- ⏳ **Q10:** Unattended loop settings + T3 support → Verify this week before bot deployment

**Can defer to later phase:**
- ⏳ **Q07:** Local listings URLs → Provide before P2 (not blocking Phase 1)
- ⏳ **Q09:** Payment provider → Decide by P4 (Phase 4, months away)
- ⏳ **Q12:** QR threat model → Decide by P7 (Q2 2027, far future)

---

## Recommended Action Plan

### TODAY (2026-11-28)

1. **Q08 decision:** Provide answers to 4 items above
   - Record in Decision Log
   - Update Phase 1 success criteria

2. **Q10 verification:** Read AGENTS.md unattended loop constraint
   - Acknowledge 60-day moratorium is noted
   - Confirm T3 support preference (optional or required?)

### THIS WEEK (By 2026-12-05)

3. **Q10 Hermes check:** Verify current plan terms
   - Check quota, rate limits, concurrent agent limits
   - No action needed if limits are sufficient

4. **Q07 listings:** Provide Waves Beach + Waves Island URLs
   - Auditor captures baseline during Week 2 work

### DEFER TO FUTURE

5. **Q09:** Decision by P4 start (Q1 2027)
6. **Q12:** Decision by P6 completion (Q1 2027)

---

## Questions for Yasser

**Copy-paste this into your next sync:**

```
✅ Q08 Decisions Needed (TODAY):
1. Gate authority: Who approves Phase 1 completion? (Yasser solo / + Board / + reviewers?)
2. N value: 20 data points sufficient or want 30+?
3. Expanded categories: Use current 4-category model or add new categories?
4. Phase 2 start: 2026-12-23 or defer to 2027-01-06?

✅ Q10 Verification (THIS WEEK):
1. T3 provider support: Optional or required for bot deployment?
2. Hermes quota: Any concerns about concurrent agent limits?

ℹ️ Q07, Q09, Q12 can defer (I have them logged for future phases)
```

---

**Everything documented and ready for your decision.**
