---
name: yt-ideas
description: Generate ranked YouTube video ideas with titles and keyword data using vidIQ. Use when the user types /yt-ideas or asks what videos to make next.
---
# /yt-ideas

## Steps
1. Arguments: optional topic. If none, use the user's channel niche (`vidiq_user_channels`, then `vidiq_channel_stats`).
2. Pull data with vidIQ tools (load via ToolSearch): `vidiq_youtube_video_idea`, `vidiq_keyword_research` for the topic, `vidiq_outliers` for proof videos.
3. Return 5 ideas as a table: Idea · Title (≤60 chars) · Main keyword · Search volume / competition · Proof video (outlier) · Why it wins now.
4. Pick #1 and give: 3 alt titles scored with `vidiq_score_title`, a thumbnail concept (text ≤4 words), and a 5-beat outline.
5. If the content is for MMS, apply the `mms-brand-guard` skill rules before finalizing.
6. Read-only: never upload, update or publish anything.
