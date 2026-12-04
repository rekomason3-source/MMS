# MMS Blueprint Reader & Showroom (V1)

Plan → door/window/trim takeoff → Excel package for Spruce → 3D room preview → customer summary.
Built to match **MMS Blueprint Reader Project Functions V1**.

## Run it (work computer)
1. Copy or clone the `MMS` folder onto the PC.
2. Double-click `create-blueprint-shortcut.bat` once. This puts an **MMS Blueprint Reader** shortcut on the Desktop.
3. Open it from the shortcut. It runs in Edge or Chrome and needs internet for the 3D, PDF and Excel libraries.

## Workflow
| Step | Do | Get |
|---|---|---|
| 1 · Plan | Load PDF → **Set Scale** → set the **Wall legend** (2x4/2x6) → trace rooms → place doors and windows | Marked-up plan |
| 2 · Takeoff & Export | Set project type, units (multifamily) and waste % → **Export Excel package** | `01_Door_Takeoff`, `02_Spruce_Prep`, `03_Verify_List`, `04_Windows_Trim` |
| 3 · 3D & Quote | Pick the main room, door line, colors, casing and base | 3D preview + Advantage-priced quote / customer summary PDF |

## AI plan reader
1. Get an API key: console.anthropic.com → API Keys (needs a Console account with billing).
2. In **1 · Plan**, paste the key → **Save key**. It's stored only on this PC.
3. Load the plan PDF → **Read plan with AI**. Claude Opus 5.5 reads the door schedule, the window schedule and the wall legend.
4. Results arrive as unplaced openings. They already count in the takeoff. Click **Place** to put one on the plan for base LF and the 3D view.
5. Review the **Verify list** before quoting. AI items marked Low confidence are flagged.

Cost is about $0.20–$1.00 per plan set, depending on page count; the app shows the cost after each read. Files must be under 30 MB.

## Rules built in
- **Jamb comes from the wall legend:** 2x4 → 4-9/16, 2x6 → 6-9/16, not set → **VERIFY**. You can override it per door.
- Advantage prehungs are 4-9/16. A 2x6 wall gets flagged **Value Eng.** (special order or extension jamb).
- **Hardware default: Satin Nickel.** Bath rooms get privacy, other interior doors passage, pairs dummy, exterior doors entry (special order).
- Sizes normalize to `3068`, `2868`, `4068 PR`. Pocket, bifold and cased openings get no LH/RH.
- Handing (MMS rule): stand in the opening with your back to the hinge jamb. Door swings open to your left = LH, to your right = RH. Interior doors are inswing, so this matches "viewed from the hall, hinges left = LH". Outswing doors are read from the inside. Written LHR/RHR converts to RH/LH, and the as-written handing is kept in a note.
- Unclear swing = **VERIFY SWING**. Confidence is High/Medium/Low; status is Clean/Review/Verify.
- Identical doors are grouped by size, swing, style, jamb and hardware, with their source marks listed.
- **Pricing comes only from Advantage Sheets 2-18-26**, checked against `MMS_Advantage_SKU_list_2026-10-31.csv`. Unmatched items become `MMS REVIEW` lines with no price.
- **Casing sets:** one PFJ 9e 5-piece set trims both sides of one door up to 3/0. Exterior and garage doors count one side.
- **Window casing rule is set per job:** 4 sides (2H + 2W, picture frame) or 3 sides (2H + W, stool/apron below). Exports record which one was used.
- **Crown** is optional (MDF Crown 49 / 46 / 45 / 5" Cove). When on, it is figured from the full room perimeter plus waste, in 16' sticks.

## Import a takeoff file (no API key)
**Import takeoff file** (step 1) loads a `.json` takeoff in the same format the AI reader returns. Use it when a Claude session reads the plan for you. Example: `samples/jada_150_griffin_takeoff.json`.

## 3D review room
If no room is drawn, step 3 builds a review room automatically: one of each door size and type on the back and right walls, and one of each window size on the left wall. Draw a room and pick it to see the real room instead.

## Spruce / ECI CSV
**Export Spruce / ECI CSV** writes `Item, Description, Qnty, Qty U/M, Unit Price, Price U/M, Disc, Ext Amt, ItemSet`, the same column order as the 812 Rocheblave export.
- Matched Advantage SKUs: ItemSet `Good - Advantage`.
- Anything without a 7-digit MMS # (review items, special-order entry sets, non-stock windows): Item `REVIEW`, ItemSet `Needs Review`.
- Staff reviews the file before importing it. The app never imports or sends anything.

## Updating products and prices
Edit the `ADV` block at the top of the script in `index.html`: SKUs, prices, casing, base, windows and hardware.

## Training mode (4 · Training)
Practice takeoffs for new staff, graded against an answer key.
1. Enter your name, pick a practice plan (Jada or RILEY), click **Load plan PDF** and pick that job's PDF. It opens on the right page.
2. Fill in size, kind, hand and jamb for each opening, plus the job totals (doors, windows, casing sets, casing sticks, base sticks).
3. Click **Grade my takeoff**. The goal is 95%. Each miss shows the right answer and the MMS rule behind it.
4. The training log keeps every graded attempt in this browser and shows which rules get missed most. **Export log (CSV)** to share it.

Answer key notes: on Jada, the 7 doors JLee marked VERIFY accept the hand or VERIFY. The 5 disputed jambs (O17, O22-O25) are not graded until JLee confirms. On RILEY, R02 is only correct as VERIFY (never guess).
Add a practice plan: add its takeoff JSON to `samples/` and its key to `TRAIN_KEYS` (built by the patch script from the JSON).
