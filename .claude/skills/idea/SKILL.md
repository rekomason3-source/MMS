---
name: idea
description: Turn a raw business idea into a working tool — classify it, pick the right build form (action command, mod, page, Zapier workflow, scheduled task), build the smallest working version, and log it. Use when the user types /idea or says "I have an idea", "can we make", "what if we had".
---
# /idea — Idea → Tool pipeline

Goal: every idea leaves as a usable tool or a logged, scored backlog item. No idea dies in chat.

## 1. Capture (1 line each — ask only for what's missing, max 1 question)
- **Job**: what gets done, for whom (staff, Reko, customers)
- **Trigger**: on demand / on a schedule / when something happens
- **Data**: where inputs live (Spruce export, Drive, Canva, vidIQ, Constant Contact, typed)
- **Output**: answer, file, draft, alert, page

## 2. Route — pick the form
| If the idea is… | Build as | Where |
|---|---|---|
| A repeatable task Claude does on request | **Action command** (skill) | `.claude/skills/<name>/SKILL.md` |
| Runs on a schedule (daily/weekly) | Action command **+ scheduled task** | skill + `create_trigger` (ask first) |
| Moves data between apps with no thinking needed | **Zapier workflow** | Zapier MCP (draft, ask before enabling) |
| Something to see/click beside the chat, a look, a guard rule | **Mod** | `mods/<name>/` + dev-mods folder |
| Something staff or customers open in a browser | **Page** | `app-center/` or published Artifact |
| A button in the Command Deck | Add to `DECK` in `mods/command-deck/hooks/register.tsx` | — |

Default to the **smallest form that works**: command > workflow > mod > page.

## 3. Score (before building anything big)
| Factor | 1–5 |
|---|---|
| Time saved per week | |
| Revenue / sales impact | |
| Build effort (5 = easy) | |
| Risk (5 = read-only/draft) | |
Total ≥ 14 → build now. 10–13 → backlog. < 10 → log and drop.

## 4. Build the v1
- Read-only or draft-only by default. Anything that sends, posts, publishes or spends needs Reko's explicit OK in chat.
- MMS-facing content → apply `mms-brand-guard`.
- Validate: skills — dry-run the steps; mods — `claude plugin validate`; pages — load in Playwright with no errors.
- Wire it in: add a Command Deck button and/or a Tool Center tile when it fits.

## 5. Log
Append a row to `ideas/IDEAS.md`: date · idea · form · score · status (built / backlog / dropped) · path. Commit and push to the working branch.

## 6. Report
Table: what was built, how to use it (exact command), what it touches, safety level, next upgrade.
