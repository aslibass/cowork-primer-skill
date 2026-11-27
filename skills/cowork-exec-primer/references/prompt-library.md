# Prompt library — Cowork exec sessions

Open this file in any Coach or Returning block that runs a prompt, and in Facilitator mode. Every prompt follows the pattern
**Outcome + Sources + Audience + Format + By when**. Replace every `[bracket]`; never assume folder or file
names. Each prompt carries a one-line **Check** note for the "review before you trust" habit.

## Starter prompts (work on any account)

1. **Catch me up** — "Catch me up on the last 7 days: decisions waiting on me, commitments I made, and items that look stalled, ranked by urgency. One paragraph plus 5 bullets."
   *Check:* items older than a week flagged as "waiting"; commitments it inferred rather than found.
2. **Meeting prep** — "Prepare me for my next meeting with [person/team]: recent communications, decisions, open issues, risks, and questions I should ask. One paragraph plus 5 bullets."
   *Check:* that it found the right meeting; anything stated from general knowledge.
3. **Inbox triage** — "What in my inbox needs me today? Draft replies for the top 3 — save them as drafts, don't send."
   *Check:* tone and facts in each draft; nothing was sent.
4. **Hero deliverable** — "Create a [one-page Word brief / 6-slide deck / Excel summary] on [topic] for [audience], using [the meeting / thread / attached file / last 30 days of email on X]. Include [sections]. Ready by [time]."
   *Check:* every number traces to a source you recognise.
5. **Decision brief** — "From my recent threads on [topic], write a decision brief for [audience]: Decision required, Options, Pros/cons, Risks, Unknowns, Recommendation. One page in Word, by [time]."
   *Check:* the options are real ones, not invented; the recommendation is labelled as a draft.
6. **Fallback (sparse data)** — "Research [public company]: strategy, last two quarters' results and top 3 risks. One-page brief for [audience], with sources."
   *Check:* the dates of the sources.
7. **Autopilot** — "Every Monday at 8am, send me (only me) a catch-up on the previous week: decisions waiting, commitments and stalled items."
   *Check:* recipient is your own address only.

8. **Day-before prep (one-off)** — in [pre-read.md](pre-read.md): results waiting at minute 0, emailed to the exec only.
9. **Four-week follow-up** — "Every Monday at 8:00 for the next 4 weeks, email me (only me) 'Your Cowork challenge this week': one 15-minute challenge at Level [n] drawn from my 30-day plan: [week 1–4 items]."
   *Check:* four occurrences, recipient is you only; listed in your profile's Automations.
10. **Leave it running** — "Turn the [reimagined deck] into a one-page board pre-read, recommendation first, and save it to my OneDrive. Don't send it."
    *Check:* approve on the Copilot mobile app; the numbers match the deck.
11. **Team sharing (draft only)** — "Draft a short email to [chief of staff / EA] sharing my prompt card below. Save as a draft; don't send."
12. **Refresh & Reimagine** — two ready-to-paste prompts (Version A "Refreshed", Version B "Reimagined") are in [refresh-and-reimagine.md](refresh-and-reimagine.md). Role variants below.
   *Check:* three key numbers traced to the Excel; [Needs input] gaps listed, not guessed.

## CEO
- "Draft a one-page leadership update for [the board / exec team] from the last [2 weeks] of my email and meetings on [priorities]: progress, risks, asks. Word, by [time]." *Check:* nothing confidential is pulled from a thread it shouldn't be.
- "Prepare me for [investor / customer / town hall] on [date]: key messages, likely hard questions with suggested answers, and 3 facts to cite, from [sources]. One page." *Check:* the facts are from your sources, not the web.
- "Summarise where my top [3] strategic initiatives stand from recent threads and meetings: owner, status, blocker, decision needed from me. Table." *Check:* status labels it inferred.

## CFO
- "Build a 5-slide board finance update for [quarter] from [attached workbook / finance threads]: results vs plan, variances with reasons, outlook, risks. PowerPoint, by [time]." *Check:* every figure matches the workbook.
- "Prepare me for the audit committee on [date]: open audit items, recent correspondence, decisions needed and questions to ask. One page." *Check:* closed items listed as open.
- "Draft variance commentary for [month] from [attached file], plain language for [business-unit leaders]. Word, half a page per unit." *Check:* reasons it guessed rather than found.
- **Refresh & Reimagine:** "Refresh [last quarter's board finance deck] with [attached Q-close workbook]: same template, flag variances over [5]% with ▲/▼ and mark [Needs input] where the data is silent. Then reimagine it as a [10]-slide CFO pack (answer first, KPI tiles, waterfall for the bridge, speaker notes) plus an Excel dashboard with live formulas." *Check:* revenue, EBITDA and cash traced to the workbook cells.

## COO
- "Create a weekly operations status for [leadership team] from the last 7 days of [project/ops] threads and meetings: on track, at risk, blocked, my decisions. One page." *Check:* owners and dates.
- "Plan the [launch / site move / event] on [date]: workstreams, owners, milestones and risks from [threads/files]. Excel tracker plus a one-paragraph summary." *Check:* owners it assigned without evidence.
- "Find recurring issues in [supplier / service] communications over the last [month]: top 3 themes with examples and a suggested fix each." *Check:* the examples are real messages.
- **Refresh & Reimagine:** "Refresh [last month's operations report] with [attached ops KPI workbook]: same layout, ▲/▼ on SLA, throughput and cost-per-unit changes, [Needs input] for missing sites. Then reimagine it as an [8]-slide ops review (top 3 messages, trend lines, RAG KPI tiles, speaker notes) plus an Excel dashboard with named tables and live formulas." *Check:* site totals add up to the workbook totals.

## CIO / CTO
- "Draft a one-page decision brief on [platform / vendor choice] for [exec team] from [threads/attached evaluation]: Decision required, Options, Pros/cons, Risks, Unknowns, Recommendation." *Check:* vendor claims taken from general knowledge.
- "Prepare me for my 1:1 with [person]: their recent projects, open asks of me, risks, and 3 questions. One paragraph plus 5 bullets." *Check:* this is about work items, not performance.
- "Summarise the status of [programme] for the board in 4 slides: outcomes, milestones, spend vs plan, risks. PowerPoint, by [time]." *Check:* spend figures against the source.

## CHRO
- "Draft a team announcement about [change] for [audience]: what is changing, why, what it means for them, where to ask questions. Under 250 words, Word." *Check:* tone; nothing about individuals.
- "From recent threads on [people programme], prepare a one-page update for [exec team]: progress, adoption signals, risks, asks." *Check:* no personal or sensitive data in the output.
- "Prepare me for [leadership offsite] on [date]: agenda themes from recent threads, open decisions, and pre-reads to send. One page." *Check:* dates and attendees.

## Sales / Commercial leader
- "Prepare a customer brief for my meeting with [account] on [date]: relationship history, recent emails and meetings, open opportunities, risks and 3 questions. One page." *Check:* opportunity values against your CRM.
- "Draft a 4-slide quarterly commercial review for [audience] from [attached pipeline file / threads]: performance, top deals, risks, asks. PowerPoint." *Check:* deal stages and amounts.
- "List accounts with no contact from me in [30] days among [named accounts], with a suggested next step each. Table." *Check:* contacts it may have missed in other channels.
- **Refresh & Reimagine:** "Refresh [last quarter's sales review deck] with [attached Q pipeline/bookings workbook]: same structure, ▲/▼ on bookings, win rate and pipeline coverage, [Needs input] where regions are missing. Then reimagine it as a [10]-slide sales story (answer first, sorted bar by region, pipeline funnel, top deals callout, speaker notes) plus an Excel dashboard with live formulas." *Check:* bookings and pipeline totals traced to the workbook.

## Public-sector executive
- "Draft a one-page ministerial / council briefing on [topic] from [threads/attached papers]: background, current position, options, risks, recommendation." *Check:* policy facts against the source papers.
- "Prepare me for [committee / stakeholder meeting] on [date]: recent correspondence, open commitments, likely questions and suggested lines. One page." *Check:* commitments it inferred.
- "Summarise public consultation responses in [attached file] into top themes with counts and representative quotes. Word, two pages." *Check:* counts match the file.
