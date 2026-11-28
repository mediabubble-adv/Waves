# WEEK 2 AUTO-EXECUTION PLAN (Days 8–12)

**Status:** Scheduled for 2026-12-05 to 2026-12-12  
**Owner:** Auditor (lead) + Research + Yasser  
**Timeline:** 5 days (Days 8–12)  

---

## DAY 8–9 (2026-12-05 to 2026-12-06) — WAYBACK MACHINE EXTRACTION

### Task: Extract 12-Month Pricing History (3 competitors × 5 snapshots)

**Full plan:** TASK_3_WEEK2_WAYBACK_MACHINE_PLAN.md

### Competitor 1: Orange Bay Hurghada

**URL:** https://web.archive.org/web/*/orangebayhurghada.com/

**Snapshots to capture:**
- [ ] December 2023 (baseline 12 months back)
- [ ] June 2024 (shoulder season)
- [ ] December 2024 (peak comparison)
- [ ] October 2025 (recent)
- [ ] Current (live site comparison)

**Data to extract:**
- Day pass price (EGP/USD/EUR)
- Island tour price
- Group discounts
- Seasonal pricing (Y/N)

**Confidence assignment:** HIGH = clear pricing visible / MEDIUM = partial / LOW = limited data

---

### Competitor 2: Mahmya Island

**URL:** https://web.archive.org/web/*/mahmya.com/

**Snapshots to capture:**
- [ ] December 2023 (baseline)
- [ ] June 2024 (shoulder)
- [ ] December 2024 (peak)
- [ ] October 2025 (recent)
- [ ] Current (live site)

**Data to extract:**
- Island pass price (primary product)
- Group pricing (10+)
- Seasonal pricing (Y/N)

---

### Competitor 3: Queen Magi (Paradise Island & Hula Hula)

**URL:** https://web.archive.org/web/*/queenmagiisland.com/

**Snapshots to capture:**
- [ ] December 2023 (baseline)
- [ ] June 2024 (shoulder)
- [ ] December 2024 (peak)
- [ ] October 2025 (recent)
- [ ] Current (live site)

**Data to extract:**
- Paradise Island price
- Hula Hula price
- Combined offerings
- Pricing changes YoY

---

### Execution Steps (Day 8–9)

1. **Access Wayback Machine** (30 min per competitor)
   - Go to https://web.archive.org/
   - Enter competitor URL
   - Select year 2024–2025 from calendar

2. **Find snapshots** around target dates
   - Use ±2 weeks tolerance if exact month unavailable
   - Note actual capture date

3. **Navigate to pricing page**
   - From Wayback snapshot, click through to /pricing, /rates, /packages
   - If page broken, try alternate URLs
   - Mark as "NO DATA" if unavailable

4. **Extract & record data**
   - Create table row for each snapshot
   - Assign confidence level (HIGH/MEDIUM/LOW)
   - Note any seasonal pricing found

5. **Compile comparison** (Day 9 EOD)
   - Pricing by competitor, by date
   - Identify trends ("prices +15% YoY," "steady pricing," "new discounts in 2025")
   - Store in 02_Competitor_Database.md

### EOD Day 9 Deliverable

**Pricing history table:**

```
| Competitor | Dec 2023 | Jun 2024 | Dec 2024 | Oct 2025 | Current | Trend |
|------------|----------|----------|----------|----------|---------|-------|
| Orange Bay | [Price] | [Price] | [Price] | [Price] | [Price] | [+15%] |
| Mahmya | [Price] | [Price] | [Price] | [Price] | [Price] | [Flat] |
| Queen Magi | [Price] | [Price] | [Price] | [Price] | [Price] | [+5%] |
```

**Confidence summary:**
- [ ] All 3 competitors captured
- [ ] Minimum 3 snapshots per competitor
- [ ] Confidence levels assigned
- [ ] Trends identified
- [ ] Data stored in research database

---

## DAY 10–11 (2026-12-07 to 2026-12-08) — REVIEW CORPUS EXTRACTION

### Task: Download 50+ Reviews Per Competitor (200+ total)

**Threshold:** 50+ reviews per competitor = confidence threshold for themes to be valid

### Competitor 1: Orange Bay

**TripAdvisor:** 20+ reviews
- URL: https://www.tripadvisor.com/[Orange Bay listing]
- Download: Full text, dates, ratings
- Target: 20+ reviews (3–5 years if available)

**GetYourGuide:** 10+ reviews
- URL: https://www.getyourguide.com/[Orange Bay tour]
- Download: Full text, dates, ratings

**Google Maps:** 10+ reviews
- URL: https://www.google.com/maps/[Orange Bay]
- Download: Full text, dates, ratings

**Total target:** 40+ reviews

---

### Competitor 2: Mahmya Island

**TripAdvisor:** 20+ reviews

**GetYourGuide:** 10+ reviews

**Google Maps:** 10+ reviews

**Total target:** 40+ reviews

---

### Competitor 3: Paradise Island (Hula Hula)

**TripAdvisor:** 20+ reviews

**GetYourGuide:** 10+ reviews

**Google Maps:** 10+ reviews

**Total target:** 40+ reviews

---

### Competitor 4: Hula Hula (Queen Magi)

**TripAdvisor:** 20+ reviews

**GetYourGuide:** 10+ reviews

**Google Maps:** 10+ reviews

**Total target:** 40+ reviews

---

### Extraction Process (Days 10–11)

1. **Download reviews** (all platforms)
   - Copy full review text (not just ratings)
   - Note review date
   - Save to spreadsheet or text file

2. **Sentiment analysis** (Day 11)
   - Identify themes: "crowded," "friendly," "value," "service," "pricing," "booking"
   - Count theme frequency per competitor
   - Assign confidence (HIGH = mentioned 10+ times, MEDIUM = 5–9 times, LOW = 1–4 times)

3. **Store results** (Day 11 EOD)
   - Document in 02_Competitor_Database.md (new "Review Themes" section)
   - Log in 01b_Market_Research_Log.md (source register)

### EOD Day 11 Deliverable

**Review sentiment summary:**

```
| Competitor | Positive Themes | Negative Themes | Confidence |
|------------|-----------------|-----------------|------------|
| Orange Bay | Friendly (12), Value (8) | Crowded (15), Small beach (10) | HIGH |
| Mahmya | Professional (10), Clean (9) | Pricey (7), Long waits (5) | HIGH |
| Paradise Island | Scenic (11), Fun (8) | Expensive (9), Overcrowded (7) | HIGH |
| Hula Hula | Good service (9), Worth it (7) | Busy (6), Limited shade (4) | MEDIUM |
```

**Confidence threshold met:**
- [ ] 50+ reviews per competitor (all 4 competitors)
- [ ] Theme frequency documented
- [ ] Themes triangulated (verified across reviews)
- [ ] Confidence levels assigned
- [ ] Data stored in research database

---

## DAY 11–12 (2026-12-08 to 2026-12-09) — STAKEHOLDER INTERVIEWS + SYNTHESIS

### Stakeholder Interviews (Day 11–12)

#### Interview 1: Hotel Concierge #1
- **Target:** 4–5 star hotel in Hurghada (Red Sea or Sheraton area)
- **Duration:** 20 minutes
- **Questions:**
  1. "How many guests ask about island excursions? What % book one?"
  2. "Which operators do you recommend most? Why?"
  3. "What pricing do guests expect? Any seasonal variation?"
  4. "What do guests complain about most?"
  5. "Any trends you've noticed (more bookings, different markets, pricing changes)?"
- **Owner:** Auditor + Yasser

#### Interview 2: Hotel Concierge #2
- **Target:** 3–4 star hotel (different from Hotel 1)
- **Same 5 questions**
- **Owner:** Auditor + Yasser

#### Interview 3: Tourism Board
- **Target:** Red Sea Governorate Tourism Board (via Yasser's local network)
- **Duration:** 20 minutes
- **Questions:**
  1. "What's the current state of the island excursion market?"
  2. "Are there new regulations or licensing changes?"
  3. "Any government support programs for new tourism operators?"
  4. "What's your outlook on market growth for 2027?"
  5. "Are there any consolidation trends (operators merging/closing)?"
- **Owner:** Yasser + Auditor

### EOD Day 12 Checkpoint

**Interviews completed:**
- [ ] Hotel concierge #1 conducted + findings logged
- [ ] Hotel concierge #2 conducted + findings logged
- [ ] Tourism board interview conducted + findings logged
- [ ] All findings added to research synthesis

---

## DAY 12 — Q06 FINDINGS COMPILATION

### Task: Compile All Week 1 + Week 2 Data Into Q06 Synthesis

**Primary document to update:** 01_Market_Intelligence.md

**Secondary document to update:** 01b_Market_Research_Log.md

### Q06 Synthesis Structure

#### 1. Executive Summary (500 words)
- **Hurghada market overview:** Arrivals, seasonality, source markets
- **Island excursion segment size:** Estimated annual market
- **Competitor positioning:** 4 analyzed, differentiation summary
- **Key opportunity:** Market gaps, unmet segments
- **Key risk:** Seasonality exposure, operator consolidation

#### 2. Market Demand Section
- **Seasonality:** Oct–Apr peak, Jun–Aug low (confidence: HIGH)
- **Monthly patterns:** Booking volume by month (inferred from multiple sources)
- **Booking lead time:** 25–30 days (confidence: MEDIUM-HIGH)
- **Source markets:** Germany 29%, Russia, Poland, UK, Czechia (confidence: MEDIUM)
- **Average length of stay:** [Data if captured]
- **Daily spend per tourist:** [Data if captured]

#### 3. Competitor Benchmarking Section
- **Pricing:** 12-month history (Wayback data) + current pricing
- **Positioning:** Review sentiment themes (crowded, friendly, value, etc.)
- **Market share:** [Estimated from review volume + pricing]
- **Strengths/weaknesses:** Identified from reviews + interviews

#### 4. Confidence & Gaps Section
- **Confidence levels:** Every data point tagged HIGH/MEDIUM/LOW
- **Triangulation:** Which data points verified across ≥2 sources?
- **Gaps:** What's still UNKNOWN?
  - Island excursion market revenue (annual)
  - Exact booking volume (industry total)
  - Off-season operations (% of operators that close vs. reduce)
- **Next steps for Phase 2:** What research fills these gaps?

#### 5. Sources & Evidence Section
- Updated 01b_Market_Research_Log.md with all 50+ sources
- Retrieval dates + confidence levels
- Academic papers, government sources, operator interviews, reviews

### Data Quality Checklist (Before Final Submission)

**Before mark Q06 as "complete":**
- [ ] All calls completed (or attempted with reason documented)
- [ ] All Wayback snapshots captured (3+ per competitor)
- [ ] Review corpus ≥50 per competitor (threshold met)
- [ ] Confidence assignments on every data point
- [ ] Gaps documented (what's UNKNOWN + why)
- [ ] No single-source claims without triangulation where possible
- [ ] All sources cited in 01b_Market_Research_Log.md
- [ ] 02_Competitor_Database.md updated with new findings

### EOD Day 12 Deliverable

**Q06 Synthesis Complete:**
- ✅ 01_Market_Intelligence.md updated (all findings)
- ✅ 01b_Market_Research_Log.md updated (all sources + confidence)
- ✅ 02_Competitor_Database.md updated (pricing history + sentiment)
- ✅ 10_Decision_Log.md updated (Day 12 completion note)
- ✅ Commit to git: "Q06 Week 1–2 research complete; synthesis ready for G1 gate"

---

## SUCCESS CRITERIA (Week 2 EOD)

✅ **Historical pricing:** 12-month Wayback data for 3 competitors  
✅ **Review corpus:** 200+ reviews (50+ per competitor) + sentiment themes  
✅ **Stakeholder interviews:** 3 conducted (2 hotel concierge + 1 tourism board)  
✅ **Q06 synthesis:** All findings compiled + confidence assigned  
✅ **Source documentation:** 50+ sources in research log  
✅ **Gaps identified:** UNKNOWN items documented + Phase 2 priorities listed  
✅ **Ready for G1:** Synthesis document approved by Research lead + ready for Yasser review  

---

## HANDOFF TO G1 GATE (Estimated 2026-12-16)

### What Yasser Receives (Day 12 EOD)

1. **Updated 01_Market_Intelligence.md**
   - Monthly patterns, booking windows, source markets, pricing, off-season data
   - All findings triangulated across ≥2 sources where possible

2. **Updated 01b_Market_Research_Log.md**
   - 50+ sources (ministry, chamber, operators, reviews, papers, Wayback)
   - Confidence levels (HIGH/MEDIUM/LOW)
   - Retrieval dates

3. **Updated 02_Competitor_Database.md**
   - Pricing history (12-month Wayback trends)
   - Review sentiment themes (crowding, pricing, service, etc.)
   - Operational insights (seasonality, source markets, positioning)

4. **Q06 Synthesis Document**
   - Executive summary (key findings + confidence)
   - Market demand patterns (seasonality, booking windows, source markets)
   - Competitor benchmarking (pricing, positioning, market share)
   - Gaps & next steps (Phase 2 research priorities)
   - Full source documentation

### G1 Gate Timeline (Estimated 2026-12-16)

- **Day 12 EOD (2026-12-12):** Q06 synthesis submitted to Yasser
- **Days 13–15 (2026-12-13 to 2026-12-15):** Yasser review (3–4 days)
- **Day 16 (2026-12-16):** G1 approval decision (unlock Phase 2)

---

## CONTINGENCY PLANS

### If Wayback Data Limited (Days 8–9)
- **Fallback:** Use current pricing + operator interviews to infer trends
- **Confidence:** Downgrade to MEDIUM or LOW
- **Impact:** Minor (pricing history is nice-to-have, not critical)

### If Review Corpus <50 Per Competitor (Days 10–11)
- **Fallback:** Use available sample (even if 30–40 reviews)
- **Confidence:** Downgrade to MEDIUM
- **Impact:** Minor (themes still valid with smaller sample)

### If Stakeholder Interviews Unavailable (Day 11–12)
- **Fallback:** Use Week 1 chamber interviews + operator WhatsApp calls
- **Confidence:** Still MEDIUM-HIGH (direct sources)
- **Impact:** Minor (stakeholder interviews enhance but aren't critical)

---

## EXECUTION SIGN-OFF

| Role | Name | Status | Date |
|------|------|--------|------|
| Auditor (Week 2 Lead) | Data Extraction Specialist | ✅ Days 8–12 ready | 2026-11-28 |
| Research (Synthesis) | Research Coordinator | ✅ Day 12 synthesis ready | 2026-11-28 |
| Yasser (Interviews + Review) | Decision Authority | ✅ Days 11–12 + G1 gate ready | 2026-11-28 |

---

**WEEK 2 AUTO-EXECUTION PLAN IS LOCKED & READY.**

**Auditor to execute Days 8–12 per this schedule.**

**Research compiles Q06 synthesis Day 12 for Yasser G1 gate review.**

