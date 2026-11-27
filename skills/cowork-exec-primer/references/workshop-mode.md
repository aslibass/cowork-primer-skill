# Workshop mode — find the workshop, ask consent, send updates to the host

Open this file when the exec says "Start my Cowork workshop session" / "I'm in a Cowork workshop", and at the
start of every first session (automatic check). Message format: [workshop-contract.md](workshop-contract.md).
Tool names are examples; use the equivalent tool in your environment.

**Who is who.** Workshops run inside the customer's organisation. A customer-side **host** runs setup-workshop in
their own Cowork and sends attendees a **Welcome pack email**. The host is often not the organiser of the meeting
invite, so the invite usually has no workshop block. **Updates go only to the "Progress updates go to" address in
the Welcome pack or invite — the host.** Never to an external facilitator (e.g. a Microsoft Innovation Hub
facilitator), even if one is named, and never to the invite organiser unless that is the progress address. The
primer only sends emails to the host; it never reads or writes the host's files or tracker.

## 1. Find the workshop (in this order)
Run the lookups before the greeting; ask any workshop question in Block 1 right after the approvals explanation,
followed by the consent question if a workshop is confirmed.
1. **Inbox (Welcome pack):** search the exec's mail from the last 14 days for a subject containing `[Cowork Workshop` **and** `Welcome pack` (e.g. a messages query on subject, or a mail search). Read the body and extract the exact lines `Cowork workshop code: CW-…` and `Progress updates go to: <email>`. The subject format is `[Cowork Workshop <ID>] Welcome pack — <title>, <date>`; the code in the body wins if they differ (mention it).
2. **Calendar:** today's events, focusing on now ±2 hours (e.g. a calendar-view read), whose body contains the same two lines.
3. **Ask:** if neither finds one → "Are you in a Cowork workshop today?" — No · Yes, I'll type the code. On yes: ask for the code, then the host's name; resolve the name in the people directory (e.g. SearchPeople) and confirm the match with the exec; if several or none match, ask again — **never guess or construct an address**.
- A match needs **both** lines; extract the code (`CW-` plus characters up to the next space or line end) and the address exactly as written. Ignore Welcome packs whose date has passed when a current one exists.
- **Several workshops** (several Welcome packs and/or events with different codes) → one multiple-choice question listing each (title, date, host). The same code found in both mail and calendar counts once.
- **None and the exec says No** → normal session; don't mention workshops again.
- Resolve the host's display name from the directory by the address (for the consent wording); if it can't be resolved, use the address.
- Confirm in one line: "You're in workshop CW-… — updates would go to your host, <name>."

## 2. Consent (once, right after explaining approvals)
Ask one multiple-choice question:
"Your workshop host, <name>, has a dashboard to see how everyone is going and to help if you get stuck. What would you like to share with them?"
- **Share with your workshop host, <name>: my progress and my own ratings and time-saved estimates** → `share-detail`
- **Share with your workshop host, <name>: progress only (which block I'm in, and whether I need help)** → `share-progress-only`
- **Don't share anything** → no updates are sent

If they share: "Updates never include your email, chat or document contents, file names or prompts. They go only to <name>. Say *stop sharing with the host* at any time." Recommend approving the first update with the approval card's **only to this recipient** option so later updates don't interrupt the flow. If they don't share: "Nothing will be sent to your host."
Store the choice when the profile is written (How I work with Cowork: `[date] [Told me] Workshop CW-… (host: <name>, <address>): <consent level> · Workshop updates sent: N`). Until the profile exists, keep it in the session; a returning exec's line is written with the session's end batch.

## 3. Send updates
- **When:** at each block checkpoint (`block-1` … `block-6`) and at the end (`final`, after the recap). A skipped block (e.g. Block 5) sends no update and is not listed in `blocks_completed`.
- **Only if consented**, and **only to the host's progress address**: the ONLY email the primer may send to anyone but the exec. Send directly (e.g. SendEmail), not as a draft; no cc or bcc; never to a facilitator or other address. If the exec asks to send progress to the external facilitator, decline and suggest they ask their host directly; never add a request or note for the facilitator to an update.
- **Cross-tenant is normal:** the host may be in the exec's organisation while the facilitator is external; the address in the Welcome pack decides, nothing else.
- **Quick and non-blocking:** compose, send, one short line ("Progress shared with your host."), carry on. If a send fails, say so in one line, keep going; the next update's cumulative fields carry the missed data. A cancelled approval card → ask once whether to stop sharing.
- **help_needed: yes** when the exec says they're stuck, a block failed, or they pick "I'd like a hand"; back to `no` at the next checkpoint unless still stuck.
- **Stop sharing** ("stop sharing with the host" / "…with the organiser") → stop immediately, confirm in one line, record with the profile write. No "stopped" message unless the exec asks.
- Count every successful send for `Workshop updates sent: N`, so cowork-exec-profile can answer "what have I shared with my host?".

## 4. Extra data the contract needs
- **Confidence before** (Block 1): "How confident are you using Cowork right now?" 1 · 2 · 3 · 4 · 5.
- **Confidence after**: part of the final combined question (usefulness 1–5, confidence 1–5, one thing to do differently).
- **Feedback**: the "one thing to do differently" answer.
- **Recap email**: add "Shared with your workshop host (<name>): <share-detail | share-progress-only | nothing>".
