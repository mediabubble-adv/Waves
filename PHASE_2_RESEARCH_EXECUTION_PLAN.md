# ✅ PHASE 2 AUTHORIZATION & EXECUTION PLAN

**Date:** 2026-11-28  
**Authorization:** Confirmed (AI Strategic Research approved)  
**Status:** PHASE 2 RESEARCH BEGINS IMMEDIATELY  

---

## PHASE 2 OVERVIEW

**Phase 2 Goal:** Validate market sizing, competitive operations, and pricing strategy assumptions from Phase 1 research.

**Timeline:** 8 weeks (Weeks 1–8, estimated Jan–Feb 2027)

**Teams:** 
- Research Lead (AI-driven analysis + web research)
- Yasser (interviews, local contacts, stakeholder engagement)
- Data Analysis (trend analysis, market modeling)

**Deliverables:** 
- Market sizing report (TAM confirmation)
- Competitive operations profile (capacity, CAC, guest satisfaction)
- Pricing strategy validation (seasonality elasticity)
- Phase 3 recommendations

---

## PHASE 2 RESEARCH PRIORITIES (Ranked)

### **🔴 PRIORITY 1: MARKET SIZING (Weeks 1–3)**

**Research Question:** What % of Hurghada's 4.5–4.8m annual tourists book island excursions?

**Current hypothesis:**
- Base case: 10% = 450–480k annual market
- Upside case: 20% = 900–960k annual market
- Each % point = ~45–96k customers

**Execution plan:**

#### **Task 1.1: Egyptian Tourism Ministry Data (Weeks 1–2)**
- **Source:** Egyptian Ministry of Tourism & Antiquities / Red Sea Governorate
- **Contact:** Uc_mail33@moi.org.eg (from Phase 1)
- **Request:** Regional tourism breakdown (Red Sea Governorate by activity type)
  - % beach activities
  - % island excursions
  - % diving/snorkeling
  - Monthly patterns
- **Method:** Follow up on Phase 1 ministry email (sent Day 1); escalate if no response
- **Owner:** Research + Yasser
- **Success:** Written breakdown confirming % booking island excursions

#### **Task 1.2: Chamber of Commerce Data (Weeks 1–2)**
- **Source:** Red Sea Chamber of Commerce / Tourism Board
- **Contact:** +20(65)3549298 (from Phase 1)
- **Request:** Hotel booking volume, island excursion penetration
  - Annual island excursion bookings (all operators combined)
  - % of guests booking (by hotel type: 3-star, 4-star, 5-star)
  - Seasonal variation
- **Method:** Formal email + phone call (from Phase 1 chamber call)
- **Owner:** Yasser + Research
- **Success:** Quantified booking volume or % penetration

#### **Task 1.3: Aggregator Data (Weeks 1–3)**
- **Source:** GetYourGuide, Booking.com, TripAdvisor (public + API if partnership available)
- **Request:** 
  - Monthly booking trends for Hurghada island excursions (last 24 months)
  - Competitor booking volume (GetYourGuide supplier data: Paradise Island, Hula Hula, etc.)
  - Review count correlation with bookings
- **Method:** 
  - Public data mining (GetYourGuide blog, Booking.com reports)
  - Direct API request (if partnership possible via Chamber introduction)
  - Reverse-engineer from review volumes + assumed conversion rates
- **Owner:** Research (AI analysis)
- **Success:** Monthly booking curve + market size estimate

#### **Task 1.4: Airbnb Analytics Validation (Week 2)**
- **Source:** AirROI (from Phase 1 data: 1,577 Airbnb homes, ~1.7k stays/month avg)
- **Analysis:**
  - % of Airbnb guests book island excursions (infer from seasonality match)
  - Per-guest spending (Airbnb data + island excursion pricing)
- **Method:** Airbnb analytics trend analysis
- **Owner:** Research (AI analysis)
- **Success:** Validation that 10–20% market penetration is reasonable

#### **Task 1.5: Hotel Concierge Survey (Weeks 2–3)**
- **Source:** 10–15 Hurghada hotels (3–5 star range)
- **Request:** 
  - What % of guests ask about island excursions?
  - What % actually book?
  - Average spend per booking
  - Seasonal variation
- **Method:** Yasser contacts via local network; structured survey
- **Owner:** Yasser
- **Success:** 10+ hotel responses confirming % penetration

**Output (End of Week 3):**
```
MARKET SIZING REPORT
- TAM estimate: 450k–960k annual customers (confirmed range)
- Base case: 600k annual customers (13% penetration)
- Average spend per customer: EUR 60 blended (EUR 70 peak + EUR 50 low season)
- Annual addressable market: EUR 36m gross revenue (all operators)
- Current 4 operators: EUR 9m/operator baseline
- Waves Year 1 target: 5–10% market share = EUR 1.8–3.6m revenue
```

---

### **🔴 PRIORITY 2: COMPETITIVE OPERATIONS (Weeks 1–4)**

**Research Question:** How do competitors operate? Capacity, CAC, guest satisfaction drivers?

**Execution plan:**

#### **Task 2.1: Wayback Machine Pricing History (Weeks 1–2)**
*Note: Planned for Phase 1 Days 8–9; executing in Phase 2 if delayed*
- **Task:** Extract 12-month pricing history (3 competitors × 5 snapshots)
  - Orange Bay: Dec 2023, Jun 2024, Dec 2024, Oct 2025, Current
  - Mahmya: Same snapshot dates
  - Queen Magi (Paradise): Same snapshot dates
- **Output:** Pricing trends table, YoY growth rates, seasonal variation
- **Owner:** Auditor (AI analysis of web archives)
- **Success:** 15 snapshots captured, pricing trends documented

#### **Task 2.2: Review Corpus Analysis (Weeks 2–3)**
*Note: Planned for Phase 1 Days 10–11; executing in Phase 2 if delayed*
- **Task:** Download 50+ reviews per competitor (200+ total)
  - TripAdvisor: 20+ per competitor
  - GetYourGuide: 10+ per competitor
  - Google Maps: 10+ per competitor
- **Analysis:** Sentiment themes (snorkeling, beach, food, crowding, value, service)
- **Output:** Sentiment matrix by competitor; NPS score inference
- **Owner:** Auditor (AI sentiment analysis)
- **Success:** 200+ reviews analyzed, themes quantified

#### **Task 2.3: Competitor Fleet & Capacity (Week 3)**
- **Source:** Queen Magi (LinkedIn, company page), Orange Bay, Mahmya (websites, interviews)
- **Request:**
  - Fleet size (number of boats)
  - Boat capacity per vessel
  - Daily departure frequency
  - Estimated daily capacity (boats × capacity × departures)
- **Method:** 
  - Website + social media audit
  - Mystery shopper observations (book trips, observe operations)
  - LinkedIn employee count → estimate staff (crew ratio)
- **Owner:** Auditor (web research) + Yasser (interviews if needed)
- **Success:** Capacity estimates ±20% confidence

#### **Task 2.4: Customer Acquisition Cost (CAC) Estimation (Week 4)**
- **Analysis:** Reverse-engineer from known data
  - GetYourGuide markup (25–35%) implies gross revenue per booking
  - Review volume on aggregators → infer booking volume
  - Aggregator spend (inferred from bid data if available) → CAC
- **Alternative:** Direct interview with competitors if willing to share
- **Output:** CAC estimate by channel (GetYourGuide, Booking, direct, hotels)
- **Owner:** Research (AI analysis)
- **Success:** CAC range ±30% confidence

#### **Task 2.5: Guest Satisfaction Drivers (Week 4)**
- **Analysis:** Correlate review themes with ratings
  - Which themes drive 4-star vs. 5-star reviews?
  - Which themes drive repeat bookings (infer from review frequency)?
  - Which themes correlate with premium pricing (EUR 70+)?
- **Output:** Guest satisfaction drivers ranked by impact
- **Owner:** Research (AI analysis of review corpus)
- **Success:** Top 5 drivers identified

**Output (End of Week 4):**
```
COMPETITIVE OPERATIONS PROFILE
- Capacity: Competitor A = X daily customers, Competitor B = Y, etc.
- CAC: GetYourGuide = EUR 10–15/booking, Direct = EUR 2–5/booking
- Guest satisfaction: Snorkeling > Beach size > Food > Price > Crowding
- Sentiment gap: Competitors 4.0–4.8★, Waves target 4.9★
- Off-season: Estimated 30–40% capacity utilization (Jun–Aug)
```

---

### **🟠 PRIORITY 3: SEASONALITY & PRICING ELASTICITY (Weeks 2–4)**

**Research Question:** Do prices vary by season? What's pricing power by month?

**Execution plan:**

#### **Task 3.1: Competitor Pricing Trends (Weeks 2–3)**
- **Source:** Wayback Machine data (from Task 2.1) + current pricing
- **Analysis:**
  - Oct–Apr pricing vs. Jun–Aug pricing
  - % premium in peak season
  - % discount in low season
  - Seasonal variation magnitude
- **Output:** Pricing elasticity curve (% change per month)
- **Owner:** Research (AI analysis)
- **Success:** Pricing elasticity quantified

#### **Task 3.2: Advance Booking Analysis (Week 3)**
- **Source:** Aggregator blog data, booking platform trends
- **Request:**
  - Do last-minute bookings (< 7 days) command different prices?
  - Do bookings 60+ days advance get discounts?
  - Which source markets book furthest in advance?
- **Method:** Aggregator blog mining (GetYourGuide trend reports, Booking.com insights)
- **Owner:** Research (web research + AI analysis)
- **Success:** Advance booking premium/discount quantified

#### **Task 3.3: Hotel Concierge Survey (Week 3)**
- **Source:** Same 10–15 hotels from Task 1.5
- **Request:**
  - What prices do you quote guests (peak vs. low season)?
  - Do you negotiate bulk discounts?
  - What % of guests book last-minute?
- **Owner:** Yasser
- **Success:** Hotel pricing perspectives captured

**Output (End of Week 4):**
```
SEASONALITY & ELASTICITY REPORT
- Peak season premium (Oct–Apr): 20–30% vs. low season
- Advance booking (60+ days): 5–10% discount vs. standard
- Last-minute booking (< 7 days): 10–20% premium vs. standard
- Pricing power: High in Dec (Christmas), Low in Jun–Aug
- Recommended Waves pricing elasticity:
  * Peak: EUR 70 → EUR 75–80 (Dec–Feb)
  * Shoulder: EUR 60–70 (Oct–Nov, Mar–Apr)
  * Low: EUR 45–55 (Jun–Aug)
```

---

### **🟡 PRIORITY 4: DIGITAL CHANNEL PERFORMANCE (Weeks 3–6)**

**Research Question:** Which aggregators drive best customers? What's ROI by channel?

**Execution plan:**

#### **Task 4.1: Aggregator Public Data (Week 4)**
- **Source:** GetYourGuide, Booking.com, TripAdvisor public data
- **Analysis:**
  - Review volume per competitor per platform (proxy for bookings)
  - Review velocity (reviews/month) by platform
  - Rating consistency across platforms
  - Seasonal fluctuation (peak vs. low season review volume)
- **Output:** Aggregator ranking by customer volume + quality
- **Owner:** Research (AI analysis)
- **Success:** Platform ranking by opportunity

#### **Task 4.2: Website Conversion Analysis (Weeks 4–5)**
- **Source:** Competitor websites (orangebayhurghada.com, mahmya.com, queenmagiisland.com)
- **Analysis:**
  - CTA clarity (how obvious is "book now"?)
  - Booking funnel friction (steps from landing → checkout)
  - Mobile optimization
  - Direct booking incentives (discount for direct vs. aggregator)
- **Output:** Website optimization recommendations for Waves
- **Owner:** Research (web audit + UX analysis)
- **Success:** Conversion optimization roadmap

#### **Task 4.3: WhatsApp Adoption Survey (Week 5)**
- **Source:** Hotel concierges, Yasser's contacts
- **Request:**
  - What % of bookings come from WhatsApp vs. web?
  - Why do guests prefer WhatsApp?
  - What's the booking speed (WhatsApp vs. web)?
- **Owner:** Yasser
- **Success:** WhatsApp business case quantified

**Output (End of Week 6):**
```
DIGITAL CHANNEL PERFORMANCE REPORT
- GetYourGuide: 40% of bookings, 4.5★ rating, fastest growth
- Booking.com: 35% of bookings, 4.0★ rating, stable
- TripAdvisor: 15% of bookings, 4.2★ rating, low volume
- WhatsApp: 5–10% of bookings, highest NPS (repeat customers)
- Direct website: <5% of bookings, highest margin but low volume
- Recommendation: Invest in GetYourGuide + WhatsApp (highest ROI)
```

---

### **🟢 PRIORITY 5: ADJACENT MARKET OPPORTUNITIES (Weeks 5–8)**

**Research Question:** What other revenue streams exist (beach club, diving, corporate)?

**Execution plan:**

#### **Task 5.1: Mainland Beach Club Market (Weeks 5–6)**
- **Source:** Mahmya beach club, Dream Beach Club, other clubs
- **Request:**
  - Annual revenue (estimated from capacity + pricing)
  - Margins vs. island excursions
  - Customer overlap with island excursions
  - Partnership opportunities (combined 2-day packages)
- **Method:** Website audit + interviews
- **Owner:** Research + Yasser
- **Success:** Beach club market sizing + synergies identified

#### **Task 5.2: Diving & Certification (Week 6)**
- **Source:** Dive schools in Hurghada (Egypt X Diving, etc.)
- **Request:**
  - Annual certifications in Hurghada (est. 1,000–5,000 divers/year)
  - Pricing (EUR 300–600 per certification course)
  - Partnership opportunities (Waves Island as training site)
  - Revenue share model (school gets %, Waves gets %)
- **Method:** Interviews + market research
- **Owner:** Research + Yasser
- **Success:** Diving partnership opportunity quantified

#### **Task 5.3: Corporate Team-Building (Week 7)**
- **Source:** Corporate travel agencies, Hurghada hotel event coordinators
- **Request:**
  - Annual corporate events in Hurghada (est. 500–2,000/year)
  - Budget per event (EUR 5,000–50,000)
  - Waves positioning (exclusive boat rental for team-building)
  - Pricing (EUR 100–150/person for exclusive group)
- **Method:** Interviews + B2B market research
- **Owner:** Yasser
- **Success:** Corporate segment TAM quantified

**Output (End of Week 8):**
```
ADJACENT MARKET OPPORTUNITIES REPORT
- Beach club synergies: 2-day packages could drive 20–30% incremental revenue
- Diving partnerships: EUR 50–100k annual revenue potential
- Corporate team-building: EUR 200–500k annual revenue potential
- Phase 3 recommendation: Launch beach club integration (Months 12–18)
```

---

## PHASE 2 EXECUTION SCHEDULE

| Week | Priority 1 | Priority 2 | Priority 3 | Priority 4 | Priority 5 |
|------|-----------|-----------|-----------|-----------|-----------|
| **W1** | Ministry data request | Wayback extraction start | — | — | — |
| **W2** | Chamber survey | Wayback complete | Pricing history | — | — |
| **W3** | Hotel survey | Review corpus download | Elasticity analysis | Aggregator audit | — |
| **W4** | — | Review analysis complete, Fleet capacity | — | Website analysis | Beach club research |
| **W5** | — | CAC estimation | — | WhatsApp survey | Diving partnerships |
| **W6** | — | Guest satisfaction analysis | — | Conversion analysis | Diving complete, Corp events |
| **W7** | — | — | — | — | Corporate complete |
| **W8** | — | — | — | — | Synthesis + Phase 3 plan |

---

## PHASE 2 DELIVERABLES (By End of Week 8)

| Deliverable | Owner | Format | Use |
|-------------|-------|--------|-----|
| **Market Sizing Report** | Research | 10+ pages | Validate TAM, Waves growth plan |
| **Competitive Operations Profile** | Auditor | 15+ pages | Inform positioning, operations strategy |
| **Seasonality & Pricing Report** | Research | 10+ pages | Lock pricing strategy, revenue forecast |
| **Digital Channel Analysis** | Research | 8+ pages | Marketing spend allocation |
| **Adjacent Market Opportunities** | Research + Yasser | 10+ pages | Phase 3 planning |
| **Phase 2 Synthesis Document** | Research | 20+ pages | Executive summary + Phase 3 recommendations |

---

## PHASE 2 SUCCESS CRITERIA

✅ **Market sizing:** TAM confirmed (confidence ≥ MEDIUM-HIGH)  
✅ **Competitive operations:** Capacity, CAC, guest satisfaction documented  
✅ **Pricing strategy:** Seasonality elasticity quantified, Waves pricing locked  
✅ **Channel performance:** ROI by platform calculated, marketing strategy finalized  
✅ **Adjacent markets:** Revenue opportunities identified for Phase 3  

---

## PHASE 2 RESEARCH TOOLS & METHODS

**AI Research (Primary):**
- Web data mining (aggregator blogs, tourism reports, public data)
- Wayback Machine (competitor pricing history)
- Sentiment analysis (review corpus)
- Market sizing (data interpolation, trend analysis)

**Interactive Research (Secondary):**
- Email/phone surveys (Yasser, Chamber, hotels)
- Interviews (competitors, partners, stakeholders)
- Website audits (competitor positioning, UX)

**No Interactive Outreach Beyond Phase 1:**
- Ministry email (already sent Day 1)
- Chamber call (already scheduled Day 2)
- Hotel concierge survey (new, Yasser to execute)

---

## PHASE 2 RISK MITIGATION

| Risk | Probability | Mitigation |
|------|-----------|-----------|
| **Ministry no response** | 40% | Use Chamber + aggregator data as fallback |
| **Limited aggregator data** | 30% | Reverse-engineer from review volumes |
| **Competitor unwilling to share** | 60% | Use CAC estimation + LinkedIn data |
| **Sample size <50 hotels** | 20% | Extend survey period if needed |
| **Phase 2 delays** | 20% | Prioritize Tasks 1.1–2.1 (highest confidence impact) |

---

## PHASE 3 PREVIEW (Subject to Phase 2 Results)

**Expected Phase 3 (Months 7–12):**
1. **Strategic planning:** Finalize Waves positioning + 5-year roadmap
2. **Operational setup:** Secure boat, hire team, build WhatsApp + website
3. **Marketing:** Hotel partnerships (15–20), review strategy, launch campaign
4. **Pricing:** Lock seasonal pricing + discount structure
5. **Adjacent markets:** Pilot beach club integration + diving partnerships

---

## PHASE 2 AUTHORIZATION & SIGN-OFF

✅ **Strategic research approved:** AI analysis complete  
✅ **Phase 2 priorities confirmed:** 5-tier research roadmap  
✅ **Resources allocated:** Research lead, Auditor, Yasser, Data analysis  
✅ **Timeline locked:** 8 weeks (Weeks 1–8, Jan–Feb 2027)  
✅ **Deliverables defined:** 5 research reports + synthesis  

**Phase 2 begins immediately after Phase 1 field research completes (est. 2026-12-12).**

---

**🚀 PHASE 2 RESEARCH EXECUTION IS AUTHORIZED.**

**All priorities scoped. All methods defined. All teams ready.**

**Next: Execute Phase 1 field research (Weeks 1–2, Yasser + Research), then transition to Phase 2 (Weeks 3+).**

