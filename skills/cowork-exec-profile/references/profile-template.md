# "My Cowork profile" — storage, template and write rules

Shared by **cowork-exec-primer** (creates the profile at the end of the first session and writes accepted
learnings and workshop sharing) and **cowork-exec-profile** (shows it, forgets items, pauses learning, resets it,
stops sharing with the workshop host, lists and cancels automations). Plain language, short, every item dated and tagged. Tool names are examples; use the equivalent
tool in your environment.

## Where it lives
- **Primary:** the exec's own user folder (syncs to OneDrive, Documents/Cowork): `cowork-exec-primer/my-cowork-profile.md`.
  - **Read:** `/mnt/user-config/cowork-exec-primer/my-cowork-profile.md` (read-only mount).
  - **Create once** — save a new file to the user folder, never overwriting (e.g. `CreateArtifact(surface="user", path="cowork-exec-primer/my-cowork-profile.md", content=…)` without overwrite). If it already exists, read it and patch instead.
  - **Update** — one batched find/replace edit per session (e.g. `EditArtifact(surface="user", path=…, patches=[{"op":"replace_text","find":…,"replace":…,"count":1}])`). If the edit fails, re-read: file present → re-anchor on what you just read (the exec may have edited it); absent → create it.
  - **Delete** (reset only, after confirmation) — e.g. `DeleteArtifact(surface="user", paths=["cowork-exec-primer/my-cowork-profile.md"])`.
  - The first write and any delete may show an approval card. Say "saved" only when the call succeeds; report the OneDrive status it returns (synced / still uploading; say nothing about OneDrive if not applicable).
  - It sits outside both skills' folders, so updating a skill never touches it.
- **Fallback** (user-folder write fails or is unavailable): the platform memory tool (e.g. save_memory / recall_memories), same short items prefixed `Cowork profile:`. Tell the exec in one line; migrate back to the file when it works and remove the memory items. Never keep two live copies.

## Tags
`- [YYYY-MM-DD] [Told me|Confirmed] <one short sentence>`. **Told me** = stated by the exec. **Noticed** = observed;
shown only at the end of a session as a proposal, written only when accepted (then **Confirmed**). The exec's
hand edits always win.

## Template (keep under ~90 lines)
```markdown
# My Cowork profile
_Owned by you. Edit or delete anything. Cowork coaching reads this at the start of each session and only
changes it with your OK. Say "show my Cowork profile" to see it, "forget …" or "reset my profile" to change it._

learning: on          <!-- off = pause learning: no new proposals -->
level: 1              <!-- progression level 1-5 -->
last_session: YYYY-MM-DD

## 1. Role & context
- [YYYY-MM-DD] [Told me] CFO, financial services; finance team of ~40
- [YYYY-MM-DD] [Told me] Key stakeholders: board, audit committee chair, CEO (roles; names only if given)

## 2. Priorities right now
- [YYYY-MM-DD] [Told me] Q4 board finance update (hero task)
- Delegation map (YYYY-MM-DD): Delegate — board pack refresh, meeting prep · Automate — Monday catch-up · Keep — investor calls
- 30-day plan: W1 refresh board pack · W2 meeting prep daily · W3 variance commentary · W4 event-driven reply drafts
- Real-world commitment: use the reimagined deck at Thursday's exec meeting

## 3. How I like my output
- [YYYY-MM-DD] [Told me] Recommendation first; one page; 1 paragraph + 5 bullets

## 4. How I work with Cowork
- [YYYY-MM-DD] [Confirmed] Starts the long task first; drafts only
- [YYYY-MM-DD] [Told me] Workshop CW-7Q4K2 (host: Sam Lee, sam.lee@contoso.com): share-progress-only · Workshop updates sent: 7 <!-- share-detail | share-progress-only | not sharing; updated when sharing stops -->

## 5. Prompts that work for me
- "Draft a one-page [update] for [audience] from [sources] covering [topics], recommendation first, by [time]."

## 6. Automations running (set up through coaching)
| Name | Type | When | Sends to | Purpose | Set up |
|---|---|---|---|---|---|
| Session-day prep | one-off scheduled | YYYY-MM-DD 08:00 | me only | catch-up + meeting brief ready at minute 0 | YYYY-MM-DD |
| Monday catch-up | scheduled, weekly | Mon 08:00 | me only | open decisions for the week | YYYY-MM-DD |
| Your Cowork challenge this week | scheduled, weekly ×4 | Mon 08:00 | me only | four-week follow-up | YYYY-MM-DD |

## 7. Skill level & next challenge
- Level 1 complete (YYYY-MM-DD). Next: Level 2 — daily habits

## 8. Things to avoid
- [YYYY-MM-DD] [Told me] Don't include FYI threads in catch-ups

## Scoreboard
| Date | Session | Usefulness (1-5) | Re-runs per deliverable | Time saved (your estimates) | Automations live |
|---|---|---|---|---|---|
| YYYY-MM-DD | L1 first session | 4 | 2 | 3 h 45 min | 2 |
**Running total time saved (your estimates):** 3 h 45 min
<!-- Adding this column to an older profile: put — in earlier rows; never back-fill estimates. -->

## 9. Change log
- YYYY-MM-DD — created profile — end of first session
- YYYY-MM-DD — first applied: recommendation first
```

## What may and may not go in
- **Allowed:** workshop code, host name and progress address, sharing choice and count of updates sent; role and work context the exec gave, priorities, delegation map, 30-day plan, real-world commitment, output and working-style preferences, prompt templates with [placeholders], automation names and purposes, level, avoid-rules, ratings, the exec's own time-saved estimates.
- **Never:** health, family, finances, credentials or other sensitive personal data; protected characteristics, stated or inferred; judgements about anyone's performance or competence; email, chat or document contents or figures from their files; names of people the exec did not give; time-saved numbers the exec did not give.
- One line per item; if a section passes ~6 items, merge or drop the oldest unconfirmed ones and log it.
