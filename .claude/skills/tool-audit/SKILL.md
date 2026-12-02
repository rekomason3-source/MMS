---
name: tool-audit
description: Audit the AI Tool Center stack — cost vs value, overlaps, gaps, cut/keep/upgrade calls. Use when the user types /tool-audit or asks which tools to keep or cut.
---
# /tool-audit

## Steps
1. Source: an exported `ai-tools.json` (Tool Center → Export) if the user provides or it exists in the repo; otherwise the seed list in `app-center/index.html`.
2. For each tool: category, status, monthly cost, uses count.
3. Output table: Tool · Cost/mo · Uses · Overlaps with · Verdict (Keep / Cut / Trial→decide / Upgrade) · Reason.
4. Flag: tools with cost > 0 and low uses; two tools doing the same job; trials older than 30 days; missing categories (e.g. no bookkeeping, no scheduling).
5. End with total spend, projected savings from "Cut", and top 3 next steps.
6. Advice only — don't change the tool list file unless asked.
