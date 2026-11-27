# Cowork workshop update — shared data contract v1

Open this file before composing any workshop update. This contract is shared with the workshop host's
**setup-workshop** skill and must match it exactly. Do not change field names, labels, order or delimiters.

## Shared data contract (must match setup-workshop exactly)
**Subject:** `[Cowork Workshop <WORKSHOP_ID>] <Attendee Name> — <stage>`, where stage is `block-1` … `block-6` or `final`.

**Body:** a two- or three-line human-readable summary, then exactly this block:
```
--- cowork-workshop-data v1 ---
workshop_id: CW-…
attendee_name: …
attendee_email: …
stage: block-3 | final
timestamp: ISO 8601 with offset
consent: share-detail | share-progress-only
blocks_completed: [1, 2, 3]
outputs: [catch-up, meeting-brief, refreshed-report, reimagined-deck, reimagined-workbook, other]
time_saved_bands: [30-60, 15-30]
time_saved_minutes_estimate: 90
usefulness_rating: 4
confidence_before: 2
confidence_after: 4
automations_set_up: 2
showcase: refreshed | reimagined | both | none
showcase_preference: refreshed | reimagined | undecided
delegation_commitments: 3
real_world_commitment: yes | no
help_needed: yes | no
feedback: "one thing to do differently…"
--- end ---
```

**Field rules:**
- `share-progress-only` sends only workshop_id, attendee_name, attendee_email, stage, timestamp, consent, blocks_completed and help_needed.
- Omit any field the exec hasn't given yet. Never invent values.
- `time_saved_minutes_estimate` is the sum of band midpoints, using this mapping: <15 = 10, 15-30 = 22, 30-60 = 45, 1-2h = 90, 2h+ = 150. The value card uses the same mapping, so both numbers always agree.
- `time_saved_bands` must use exactly these labels: `<15`, `15-30`, `30-60`, `1-2h`, `2h+`.
- `outputs` must use only the listed values.

## Notes for filling it in (not part of the contract)
- In the template above, `|` separates allowed values and the lists are examples: write ONE value per scalar field (e.g. `stage: block-1`) and only the real items in each list.
- Keep the fields in the order shown; skip omitted fields without leaving blank lines; nothing after `--- end ---`.
- Field sources: `blocks_completed` = blocks whose checkpoint is done; `outputs` = finished outputs mapped to the listed values (anything else → `other`, never a file name); `time_saved_bands` = the exec's answers in order, skips excluded; `usefulness_rating`, `confidence_after`, `feedback` = the final combined question (so they first appear at `final`); `confidence_before` = Block 1 question; `automations_set_up` = scheduled/event tasks the exec approved in the session; `delegation_commitments` = items in the Delegate column of the delegation map; `real_world_commitment` = yes once named; `showcase` = which Refresh & Reimagine versions were delivered (`none` if not run); `showcase_preference` = the answer to "which would you send to the board?" (`undecided` for "a mix"/"neither yet").
- `feedback` is the exec's own words, in double quotes, one line, with no email, chat or document contents, file names or prompts; shorten if needed and escape inner quotes.
- Summary lines only describe progress (blocks done, help needed and, with `share-detail`, the exec's own estimates): never requests, messages or notes for anyone else, including a facilitator.
- Summary lines follow the consent level too: with `share-progress-only`, say only the block reached and whether help is needed (no ratings, confidence, time saved, output names or showcase details).
- `timestamp` is the send time in the exec's time zone with offset, e.g. `2026-11-27T10:12:00+11:00`.

## Example — block-1, share-detail
**Subject:** `[Cowork Workshop CW-7Q4K2] Priya Natarajan — block-1`
```
Priya has finished Block 1 (welcome and anchor) and started her long build.
No help needed right now.

--- cowork-workshop-data v1 ---
workshop_id: CW-7Q4K2
attendee_name: Priya Natarajan
attendee_email: priya.natarajan@contoso.com
stage: block-1
timestamp: 2026-11-27T10:12:00+11:00
consent: share-detail
blocks_completed: [1]
confidence_before: 2
help_needed: no
--- end ---
```
