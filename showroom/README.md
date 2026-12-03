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
- Unclear swing = **VERIFY SWING**. Confidence is High/Medium/Low; status is Clean/Review/Verify.
- Identical doors are grouped by size, swing, style, jamb and hardware, with their source marks listed.
- **Pricing comes only from Advantage Sheets 2-06-26.** Unmatched items become `MMS REVIEW` lines with no price.

## Updating products and prices
Edit the `ADV` block at the top of the script in `index.html`: SKUs, prices, casing, base, windows and hardware.
