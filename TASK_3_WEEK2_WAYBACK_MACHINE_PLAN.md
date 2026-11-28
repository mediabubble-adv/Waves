# TASK 3: WEEK 2 WAYBACK MACHINE PLAN — PRICING HISTORY EXTRACTION

**Timeline:** Days 8–9 (2026-12-05 to 2026-12-06)  
**Owner:** Auditor (data extraction specialist)  
**Goal:** Extract 12-month pricing history for 3 competitors (Orange Bay, Mahmya, Queen Magi/Paradise)  
**Method:** Internet Archive (archive.org) snapshots at 3-month intervals  
**Expected output:** Pricing trends table + confidence assessment  

---

## Strategy: What We're Looking For

### Why This Matters

Pricing history reveals:
- **Seasonality patterns:** Do competitors raise prices in peak season (Oct–Apr)?
- **Demand elasticity:** How much do prices fluctuate?
- **Market positioning:** Which operators are premium vs. budget?
- **Booking windows:** When do prices change (advance vs. last-minute)?

### Success Criteria

**For EACH competitor:**
- ✅ 3+ Wayback Machine snapshots (12 months apart, or as close as available)
- ✅ Pricing data extracted (day-pass price, island tour price, any packages)
- ✅ Dates noted (when snapshot was taken)
- ✅ Confidence assignment (HIGH = clear pricing visible, LOW = partial or unclear)

---

## Three Competitors to Archive

### Competitor 1: Orange Bay Hurghada

**Website:** https://www.orangebayhurghada.com/

**Wayback Machine URL:**  
https://web.archive.org/web/*/orangebayhurghada.com/

**Snapshots to capture:**
- [ ] December 2023 or closest date (baseline 12 months back)
- [ ] June 2024 (mid-point, shoulder season)
- [ ] December 2024 (peak season comparison)
- [ ] November 2025 (most recent)
- [ ] Current pricing (compare to last Wayback snapshot)

**Pricing pages to look for:**
- /pricing, /rates, /packages, /booking, /tours
- Look for: Day pass price (EGP/USD/EUR), group discounts, seasonal pricing

**Data to extract:**
```
Date | Day Pass Price | Island Tour Price | Discount Structure | Confidence
Dec 2023 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Jun 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Dec 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Nov 2025 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Current  | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
```

---

### Competitor 2: Mahmya Island

**Website:** https://www.mahmya.com/

**Wayback Machine URL:**  
https://web.archive.org/web/*/mahmya.com/

**Snapshots to capture:**
- [ ] December 2023 (12 months back)
- [ ] June 2024 (shoulder season)
- [ ] December 2024 (peak comparison)
- [ ] November 2025 (recent)
- [ ] Current pricing (live from mahmya.com)

**Pricing pages to look for:**
- /pricing, /rates, /faq, /booking, /packages
- Mahmya is primarily island-focused; look for: Island pass price, group rates, season pricing

**Data to extract:**
```
Date | Island Pass Price | Group Price (10+) | Seasonal Pricing | Confidence
Dec 2023 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Jun 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Dec 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Nov 2025 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Current  | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
```

---

### Competitor 3: Queen Magi (Paradise Island & Hula Hula)

**Website:** https://www.queenmagiisland.com/ or primary site

**Wayback Machine URL:**  
https://web.archive.org/web/*/queenmagiisland.com/

**Snapshots to capture:**
- [ ] December 2023 (12 months back)
- [ ] June 2024 (shoulder)
- [ ] December 2024 (peak)
- [ ] November 2025 (recent)
- [ ] Current pricing

**Pricing pages to look for:**
- /pricing, /paradise-island, /hula-hula, /booking, /rates
- Queen Magi operates 2 properties; extract BOTH if available, or note if combined

**Data to extract:**
```
Date | Paradise Price | Hula Hula Price | Combined Offer | Confidence
Dec 2023 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Jun 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Dec 2024 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Nov 2025 | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
Current  | [Price] | [Price] | [Yes/No] | [HIGH/MED/LOW]
```

---

## Execution Steps (Day 8–9)

### Step 1: Access Wayback Machine (30 min per competitor)

1. Go to https://web.archive.org/
2. Enter competitor URL (e.g., orangebayhurghada.com)
3. Click "BROWSE HISTORY"
4. Select year 2024–2025 from calendar on right side

### Step 2: Find Pricing Snapshots

1. Look for snapshots around these dates:
   - **Dec 2023** (peak season baseline)
   - **Jun 2024** (low season baseline)
   - **Dec 2024** (peak season comparison)
   - **Oct 2025** (most recent before now)

2. If exact month unavailable:
   - Use closest available snapshot within ±2 weeks
   - Note the actual date captured (e.g., "Dec 15, 2023")

### Step 3: Navigate to Pricing Page

1. From Wayback snapshot, click through to pricing/rates page
2. Take screenshot or copy pricing table
3. If pricing page broken or moved:
   - Try alternate URLs (/rates, /packages, /booking, /tours)
   - If unavailable, mark as "NO DATA — page not captured"

### Step 4: Extract & Record Data

1. Create table row for each snapshot:
   ```
   | Date (from Wayback) | Day Pass / Island Pass Price | Discount? | Confidence |
   | Dec 15, 2023 | EGP 1,500 or USD 50 | Group: 20% off | HIGH |
   ```

2. Confidence levels:
   - **HIGH:** Clear pricing visible on official page, currency stated
   - **MEDIUM:** Pricing partially visible, prices for different packages mixed
   - **LOW:** Very limited info, pricing inferred or only partial (e.g., "starting at X")

### Step 5: Compile Comparison

After all 3 competitors:

1. Create summary table: Pricing by competitor, by date
2. Identify trends:
   - "Orange Bay raised prices ~15% from Dec 2023 to Dec 2024"
   - "Mahmya held prices steady across seasons (no seasonal pricing visible)"
   - "Queen Magi introduced group discount (new in Jun 2024)"

3. Store in: `02b_Competitor_Brand_Audits.md` or new section

---

## Fallback Plan (If Wayback Data Limited)

**If pricing history unavailable:**

1. Use current pricing (from live websites) + operator interviews (Day 7 or Week 2)
2. Ask operators: "How have prices changed in the last 12 months?"
3. Downgrade confidence to MEDIUM or LOW
4. Note gap: "Historical pricing unavailable; current pricing captured [date]"

---

## Tracking & Output

**Store results in:**
- `02_Competitor_Database.md` — add new "Pricing History" section
- `01b_Market_Research_Log.md` — log source (Wayback), retrieval date, confidence

**Example output entry:**
```
## Pricing History (From Wayback Machine, Days 8–9)

### Orange Bay
- Dec 2023: EGP 1,500 day pass (HIGH confidence)
- Jun 2024: EGP 1,500 day pass (HIGH confidence — no seasonal adjustment detected)
- Dec 2024: EGP 1,800 day pass (MEDIUM confidence — partial pricing visible)
- Trend: ~20% increase over 12 months; no seasonal pricing found

### Mahmya
- Dec 2023: EGP 2,000 island pass (HIGH)
- Jun 2024: EGP 2,000 island pass (HIGH)
- Dec 2024: EGP 2,100 island pass (HIGH)
- Trend: Steady ~5% annual increase; flat pricing by season
```

---

## Time Budget

| Task | Time |
|------|------|
| Access Wayback + navigate Orange Bay | 30 min |
| Extract Orange Bay 5 snapshots | 30 min |
| Access Wayback + navigate Mahmya | 30 min |
| Extract Mahmya 5 snapshots | 30 min |
| Access Wayback + navigate Queen Magi | 30 min |
| Extract Queen Magi 5 snapshots | 30 min |
| **Subtotal (data extraction)** | **3 hours** |
| Compile comparison table | 30 min |
| Update 02_Competitor_Database.md | 30 min |
| **Total (Days 8–9)** | **~4–5 hours** |

---

## Success Criteria

✅ 3+ snapshots per competitor captured  
✅ Pricing data extracted (or marked "unavailable")  
✅ Confidence levels assigned  
✅ Comparison table completed  
✅ Results stored in competitor database  
✅ Trends documented (e.g., "prices stable" or "15% increase")  

---

## Ready to Execute

**Days 8–9 (2026-12-05 to 2026-12-06):**
- Auditor executes Wayback extraction
- Results compiled by EOD Day 9
- Input to Q06 synthesis (Day 12)

**Question?** See `q06-tracker.md` for real-time status and any blockers.

---

**This feeds into final Q06 findings + G1 gate (2026-12-16).**
