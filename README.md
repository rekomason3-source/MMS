# Spruce POS Desktop Launcher

Quick setup to access ECI Spruce POS as a desktop app on Windows.

## Setup (One-Time)

1. **Set your Spruce URL**: Open `launch-spruce.bat` in Notepad and replace the URL on the `set SPRUCE_URL=` line with your actual Spruce login URL.

2. **Create the desktop shortcut**: Double-click `create-desktop-shortcut.bat`. This places a "Spruce POS" shortcut on your Desktop.

3. **Done!** Double-click the "Spruce POS" shortcut on your Desktop to launch Spruce in a clean app window (no browser toolbar/address bar).

## How It Works

- Opens Spruce in Microsoft Edge (or Chrome) in **app mode** — looks and feels like a native desktop application.
- No browser tabs, address bar, or toolbars — just Spruce.
- Falls back to your default browser if neither Edge nor Chrome is installed.

## Files

| File | Purpose |
|------|---------|
| `launch-spruce.bat` | Main launcher script (set your URL here) |
| `launch-spruce.vbs` | Silent wrapper so no console window flashes |
| `create-desktop-shortcut.bat` | Run once to create the Desktop shortcut |

---

# AI Tool Center

Single-page launchpad for every AI/business tool we run — `app-center/index.html`.

| Feature | Detail |
|---|---|
| Launch | One-click open, grouped by category, pinned favorites |
| Manage | Add / edit / delete tools, status (Live / Needs setup / Trial), monthly cost |
| Track | Totals for tools, live count, monthly spend; most-used float to top |
| Command bar | Press `/` or Ctrl+K: type `/canva`, `/claude`, etc. Thumbnails, ↑↓ + Enter, 1–9 quick pick, system commands (`/add`, `/theme`, `/export`, `/pinned`) |
| Portable | Export / Import JSON to move your list between PCs |

**Run:** double-click `app-center/launch-app-center.bat` (Windows), or open `index.html` in any browser. Data saves in that browser. Press `/` to search.

---

# Action Commands (Claude Code)

Type these in a Claude Code session opened on this repo (start a new session after pulling to load them).

| Command | Does | Uses | Safety |
|---|---|---|---|
| `/sales-report [week]` | Sales summary, top items, slow movers, reorder watch | Spruce export in Google Drive | Read-only |
| `/yt-ideas [topic]` | 5 ranked video ideas, titles, outline | vidIQ | Read-only |
| `/social-post <promo>` | Captions per platform + Canva graphic draft | Canva | Draft only |
| `/email-blast <offer>` | Scored subject lines + email saved as draft | Constant Contact | Draft only, never sends |
| `/tool-audit` | Keep / cut / upgrade calls on the tool stack | Tool Center list | Advice only |

Files live in `.claude/skills/<command>/SKILL.md` — edit them to change behavior.

---

# Mods (Claude app add-ons)

| Mod | Does |
|---|---|
| `mods/command-deck` | Side pane of one-tap action-command buttons, run counters, `/deck` to reopen |
| `mods/mms-theme` | MMS brand look (navy `#10203F`, yellow `#FFDC0C`, white) in the Claude desktop & mobile apps |

# Idea → Tool Pipeline

Type `/idea <your idea>` (or tap 💡 in the Command Deck). Claude captures it, routes it to the smallest form that works (command → Zapier workflow → mod → page), scores it, builds a safe v1, and logs it in `ideas/IDEAS.md`.
