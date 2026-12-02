---
name: email-blast
description: Draft a Constant Contact email campaign (subject lines, body, CTA) and save it as a draft. Use when the user types /email-blast or asks for a customer email/newsletter.
---
# /email-blast

## Steps
1. Arguments: offer or news to send. Ask once if missing.
2. Apply `mms-brand-guard` rules for MMS content.
3. Write 3 subject lines; score each with `mcp__Constant_Contact__public_render_subject_line_score`; pick the best.
4. Body: hook line, 2–3 short paragraphs or bullets, one clear CTA button, sign-off. Mobile-first, under 150 words.
5. Save as a draft with `mcp__Constant_Contact__create_email` (load via ToolSearch). Show the preview (`get_email_html_preview`).
6. Never schedule or send. Tell the user to review and send from Constant Contact, or say "schedule it" explicitly — then run `check_email_schedule_readiness` first and confirm the list and time.
