# Copilot Cowork Executive Workshop Kit

Three Microsoft Copilot Cowork custom skills for running a **hands-on, 90-minute first Cowork session for executives**. The session gets better for each exec over time, and a host can track the whole workshop on a live dashboard and receive a report automatically.

| Skill | Who installs it | What it does |
|---|---|---|
| [`cowork-exec-primer`](skills/cowork-exec-primer) | Every participant | Coaches the exec through a 90-minute session on their own work, then shorter follow-up challenges. Includes the Refresh & Reimagine report exercise, a value card, a delegation map, and optional workshop progress updates sent to the host. |
| [`cowork-exec-profile`](skills/cowork-exec-profile) | Every participant | Shows the exec what the coaching has learned about them and lets them change it: forget, pause, reset, view or cancel automations, see what's been shared with the host, or stop sharing. |
| [`setup-workshop`](skills/setup-workshop) | The workshop **host** only | Finds the meeting invite and builds the Welcome pack, workshop folder and tracking workbook. Shows a live dashboard during the session and sends the post-workshop report at a time the host chooses. |

## How a workshop runs

```
Host (customer org)                         Participants (same org)
───────────────────                         ───────────────────────
"Set up a Cowork workshop"                  Install the 2 participant skills
 ├─ reads attendees from the invite          (from the Welcome pack instructions)
 ├─ creates folder + tracker in OneDrive
 ├─ drafts the Welcome pack  ───────────►   Welcome pack email: code + host address
 └─ schedules the report (e.g. 6:00 pm)
                                            "Start my Cowork workshop session"
                                             ├─ finds the code in the Welcome pack
                                             ├─ asks what they'll share (detail / progress only / nothing)
"Show the workshop dashboard"   ◄────────── └─ emails progress after each block (with consent)
 └─ live dashboard on the room screen
6:00 pm: report emailed to host / leader
```

- **No file sharing is needed.** Participants email their progress to the host. The host's Cowork matches each update by the workshop code and the attendee list, then adds it to the tracker.
- **The facilitator never receives individual data.** The host can choose to send the facilitator a draft summary with totals only and no names.
- **Progress and experience, not performance.** All figures are self-reported. There are no rankings, leaderboards or competence scores. Each participant chooses what to share.

## Install

**Participants** need `cowork-exec-primer` and `cowork-exec-profile`. **The host** also installs `setup-workshop`.

1. Download this repository (Code → Download ZIP), or get the folders from the host's shared folder.
2. Copy each skill folder, with everything inside it, into **OneDrive › Documents › Cowork › skills**. The folder name must stay the same as the skill name.
3. Start a new Cowork session. Cowork finds custom skills automatically.

For larger rollouts, a Microsoft 365 admin can package the skills as a plugin.

**Prerequisites:** Microsoft 365 Copilot licence, Cowork enabled, OneDrive. The Copilot mobile app is optional, for approvals on the go. Check with your IT team that custom skills are allowed.

## The participant session (cowork-exec-primer)

| Time | Block | What happens |
|---|---|---|
| Before | Results waiting | A prompt scheduled the day before has their catch-up and meeting brief ready when they arrive |
| 0–10 | Welcome and anchor | Pick a real task, learn the five habits and how approvals work, and start the long build (e.g. Refresh & Reimagine) |
| 10–30 | First wins | Catch-up and meeting prep while the build runs, then a review pass |
| 30–60 | Review and refine | Compare the two report versions side by side and refine one |
| 60–75 | Autopilot | One scheduled task and a four-week challenge follow-up |
| 75–90 | Value and commitments | Value card (their own time-saved estimates), delegation map and 30-day plan, real-world commitment, recap draft, and one task left running |

**The five habits:** give it context · delegate the outcome · run in parallel · steer and refine · review before you trust.

**Refresh & Reimagine:** the exec provides their current Excel data and last period's report. Cowork builds a **Refreshed** version in the old template, plus a **Reimagined** executive deck and Excel workbook that show off Cowork's design capability.

**Personalisation:** a profile in the exec's own OneDrive records only what they accept. Every personalised output says what it used, and the exec can view, edit, pause or reset the profile at any time.

## Facilitator kit (in `cowork-exec-primer/references/`)

- `facilitator-checklist.md`: pre-session checklist, timed agenda, fallbacks, host setup
- `dry-run-script.md`: rehearsal script with a timing sheet and feedback form
- `troubleshooting.md`: what to say and do when something stalls
- `pre-read.md`: one-page pre-read, including the day-before prompt
- `assets/`: fictitious Contoso sample sales workbook and a matching, deliberately dated Q2 deck, as backup data

The facilitator deck, [`docs/Copilot Cowork Executive Workshop - Facilitator Deck.pdf`](<docs/Copilot Cowork Executive Workshop - Facilitator Deck.pdf>), has 27 participant-session slides and a facilitator appendix covering how it runs, the timeline, cohorts and troubleshooting.

See [`docs/sample-dashboard.html`](docs/sample-dashboard.html) for a sample host dashboard built from fictitious data.

## Repository layout

```
.
├── README.md
├── docs/                       sample-dashboard.html, facilitator deck (PDF)
└── skills/
    ├── cowork-exec-primer/     SKILL.md, references/ (13 files), assets/ (2 sample files), scripts/
    ├── cowork-exec-profile/    SKILL.md, references/profile-template.md
    └── setup-workshop/         SKILL.md, references/ (5 files), assets/sample-submissions.txt
```

## Acknowledgements and sources

The design draws on publicly available approaches to teaching Cowork, including Microsoft Learning's Cowork workshop materials, the Microsoft Copilot Immersion Experience Cowork lab and the community Copilot Cowork Dojo. All content here is original wording. All sample data is fictitious.

- [Copilot Cowork overview](https://learn.microsoft.com/en-us/copilot/cowork/)
- [Get started with Copilot Cowork](https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/get-started)
- [Use Copilot Cowork](https://learn.microsoft.com/en-us/copilot/cowork/use-cowork)
- [Copilot Cowork product page](https://www.microsoft.com/en-us/copilot/features/cowork)

Capabilities are described as of November 2026.
