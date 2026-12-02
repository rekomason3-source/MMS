---
name: sales-report
description: Pull the latest Spruce POS sales export from Google Drive and summarize sales, top items and low-stock risks. Use when the user types /sales-report or asks for a sales or inventory snapshot.
---
# /sales-report

Spruce POS has no direct connector. Source data = a Spruce report export (CSV/XLSX/Google Sheet) saved to Google Drive.

## Steps
1. Arguments: optional period (`today`, `week`, `month`, or a date range). Default `week`.
2. Search Google Drive (`mcp__Google_Drive__search_files`) for the newest file whose name contains "Spruce", "sales" or "inventory". If several match, use the newest; if none, stop and tell the user: "Export a Spruce sales report to Drive (name it `Spruce Sales YYYY-MM-DD`) and rerun /sales-report."
3. Read it (`read_file_content` / `download_file_content`). Never edit or trash it.
4. Report, in this order:
   | Section | Content |
   |---|---|
   | Headline | Total sales, transactions, avg ticket, vs prior period if data allows |
   | Top 10 | Items by revenue and by units |
   | Slow movers | Items with stock on hand but ≤1 sale in the period |
   | Reorder watch | Items whose on-hand < 2× period sales (if inventory columns exist) |
   | 3 actions | Concrete moves: reorder, promote, markdown |
5. State the file used and its date. If a column is missing, say which section was skipped — never invent numbers.
