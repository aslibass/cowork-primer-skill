---
name: cowork-exec-profile
description: |
  Shows and controls the executive's "My Cowork profile" built by Cowork
  coaching sessions: what the coaching knows about them, how it
  personalises their output, what they share with a workshop host,
  and the automations it set up. Use when the user says "show my Cowork
  profile", "what do you know about me" (about Cowork coaching), "how have
  you personalised this", "forget that I prefer PowerPoint", "pause
  learning", "reset my profile", "stop sharing with the host", "what have
  I shared with my host?", "show my automations" or "cancel my
  Cowork automations". Do NOT use for running a coaching session, next
  challenge or report refresh (use cowork-exec-primer), for a host setting up
  or tracking a workshop (use setup-workshop), or for general
  Copilot memory questions.
metadata:
  category: productivity
  icon: PersonInfo
---

## Overview
The companion to **cowork-exec-primer**. The primer runs sessions and, at the end of each, writes only the
learnings the exec accepted. This skill lets the exec **see and control** that profile and the automations the
coaching set up. The profile is the exec's: stored in their own OneDrive user folder, visible, editable,
deletable, never shared unless they choose. Tool names in brackets are examples; use whichever tool in this
environment does the same job.

## When to Use
- "Show my Cowork profile", "what do you know about me" (Cowork coaching context), "how have you personalised this"
- "Forget [item]", "pause learning", "resume learning", "reset my profile", "I edited my profile"
- "Show my automations", "cancel my Cowork automations", "stop the weekly challenge emails"
- "Stop sharing with the host" (or "…with the organiser"), "what have I shared with my host?"

## When NOT to Use
- Running a first session, a next challenge, or Refresh & Reimagine: use **cowork-exec-primer**
- General "what do you know about me" about Copilot memory or the directory, with no Cowork coaching profile: answer directly
- Facilitators or hosts asking about an exec's profile: decline; it is visible only to the exec unless they share it
- A host setting up a workshop, its tracker, dashboard or report: use **setup-workshop**
- Automations not set up through coaching, unless the exec asks to include them

## Workflow
1. **Load the profile.** Read `cowork-exec-primer/my-cowork-profile.md` from the exec's user folder (mounted read-only at `/mnt/user-config/cowork-exec-primer/my-cowork-profile.md`). Not there → check the memory fallback (e.g. recall_memories, "Cowork profile:"). Still nothing → say "You don't have a Cowork profile yet — it's created at the end of your first coaching session (say *run my first Cowork session*)." Stop. Storage, format and write rules: [references/profile-template.md](references/profile-template.md).
2. **Route the request** to one action below. Ask one multiple-choice question (e.g. AskUserQuestion) only when the request is ambiguous or needs confirmation.
3. **Write only with the exec's OK**, as one batched edit to the profile file (e.g. EditArtifact on the user surface) plus one change-log line `YYYY-MM-DD — <what> — at your request`. Say it is saved only when the write succeeds; report the OneDrive status it returns. If the write fails, re-read the file and re-anchor; if it still fails, say so in one line and use the memory fallback.

### Show the profile ("show my Cowork profile", "what do you know about me", "how have you personalised this")
Render a card (e.g. render_ui; else markdown) with only what the file holds:
- **Who you are** — role & context; workshop host sharing level (if any); **Priorities** — incl. delegation map, 30-day plan, real-world commitment
- **How you like your output**; **How you work with Cowork**; **Things to avoid**
- **What's working** — top 2–3 prompts
- **Automations live** — from section 6
- **Your level & next challenge**
- **Scoreboard trend** — sessions, usefulness trend, re-runs trend, running total time saved (labelled "your estimates")
- **Recently learned** — last 3 change-log lines with dates (fewer if fewer exist)
End with the file location to open or edit in OneDrive, and the controls: "forget …", "pause learning", "reset my profile", "show my automations". For "how have you personalised this", also list which items are applied to outputs (the `Personalised using:` items).

### Forget an item ("forget X")
Find matching item(s). None → say so and show the closest section. One or more → show the exact line(s) and ask: Remove · Keep. On Remove, delete only those lines and log `forgot "<item>"`. Never touch other items.

### Pause / resume learning
Set `learning: off` or `on`, log it. While off, sessions still apply the profile but propose nothing new.

### Reset the profile ("reset my profile")
Show a one-line summary of what will be deleted; ask: Delete my profile · Keep it. On Delete, delete the file (e.g. DeleteArtifact on the user surface, which may show its own approval) and any memory-fallback items; say it is gone only on success. Ask separately whether to cancel coaching automations too (default: keep them). Next session starts as a first session.

### Workshop host sharing ("stop sharing with the host", "what have I shared with my host?")
- **What have I shared:** read the workshop line in section 4 (How I work with Cowork) and show: workshop code, host name and the address updates go to, sharing level (`share-detail` = progress plus your own ratings and time-saved estimates; `share-progress-only` = which block you're in and whether you need help; not sharing), and **Workshop updates sent: N**. Add: "Updates never include email, chat or document contents, file names or prompts." Updates go only to the host — never to an external facilitator. No workshop line → "You haven't shared anything with a workshop host."
- **Stop sharing:** if a coaching session is running in this conversation, no further workshop updates are sent from now on (say so). Update the section-4 line to `not sharing (stopped YYYY-MM-DD)`, keeping the count, and log it. Updates already sent can't be recalled; say the host keeps what they received and the exec can ask them to delete it. Nothing is sent to the host about stopping unless the exec asks.

### Hand edits
If the file differs from the last change-log state, treat the exec's edits as **Told me**, never revert them, and mention "I see you updated X" once.

### Show my automations
1. List section 6 (Automations running) of the profile.
2. Where possible, also list the exec's scheduled and event-driven tasks (e.g. GetScheduledPrompts, GetEventTriggers) and mark which match the profile; flag profile entries no longer found ("may have ended or been removed") and coaching-named tasks missing from the profile.
3. Table: Name · Type · When · Sends to · Purpose · Status. Then: "Manage them any time in Cowork home > Automations."

### Cancel my Cowork automations
1. Show the list (as above). Ask one question: Cancel all coaching automations · Pick which · Keep them.
2. Confirm the exact items, then cancel each with the environment's cancel tool where it can reach that task (e.g. DeleteScheduledPrompt, DeleteEventTrigger — some environments only let a conversation cancel its own tasks). Report per item: cancelled / not cancelled here (with the reason) — never claim a cancel that did not succeed.
3. **Only for items whose cancel succeeded**, move them in section 6 to "Cancelled YYYY-MM-DD" and log it. For the rest, point to Cowork home > Automations and offer: "Say *I cancelled it* and I'll update your profile."

## Output format
- Show: one card, sections as above, ≤25 lines, then the file location and controls line.
- Changes: one line on what changed, plus the change-log line written. Automations: a table plus per-item results.

## Example
> **Your Cowork profile** — CFO, financial services · Level 2 (daily habits)
> **How you like your output:** recommendation first · one page · 1 paragraph + 5 bullets
> **Automations live (2):** Monday 08:00 catch-up · Your Cowork challenge this week (2 of 4 left)
> **Scoreboard:** 3 sessions · usefulness 4 → 4 → 5 · 6 h 30 min saved (your estimates)
> **Recently learned:** 19 Nov — three risks max · 12 Nov — audit committee priority · 5 Nov — profile created
> Open or edit: OneDrive › Documents › Cowork › cowork-exec-primer › my-cowork-profile.md · Say "forget …", "pause learning", "reset my profile" or "show my automations".

## Guardrails
- Show only what the profile holds; never infer, embellish or add data from email, files or the directory.
- Never store or display sensitive personal data (health, family, finances, credentials), protected characteristics, judgements about anyone's performance or competence, or email/document contents.
- Never write, delete or cancel without the exec's confirmation in this conversation; delete and cancel actions are irreversible, so confirm the exact items first.
- The profile is the exec's alone: never show it to, or summarise it for, a facilitator or anyone else unless the exec explicitly asks to share it.
- Never claim a save, delete or cancel succeeded until the tool returns success; on failure say so plainly.
