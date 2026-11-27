# workshop-tracker.xlsx — specification

Build with the xlsx skill using **live formulas** (no pasted values in Summary). Use Excel tables so formulas grow
with new rows. Font: Segoe UI / Aptos; header fill dark navy `#1F2A44`, white bold text; freeze the header row.

## Sheet 1 — Roster (table `tblRoster`)
| Col | Header | Content |
|---|---|---|
| A | Name | From the invite |
| B | Email | From the invite (lower-case) |
| C | Consent | Formula: latest `consent` from Submissions, else "Not shared" / "Unknown" (see below) |
| D | Status | Formula: Not started · In block N · Finished |
| E | Blocks completed | Formula: count from latest submission |
| F | Help needed | Formula: latest `help_needed` |
| G | Last update | Formula: latest timestamp |
| H | Opted out (manual) | Host types "yes" if the attendee said they won't share |
| J | Skills installed? | yes / no / unknown — formula below; host may override in K |
| K | Skills installed (manual) | Host types yes/no if the attendee told them (e.g. before the day) |

Formulas (row 2, fill down; Submissions table `tblSub`):
- G2 `=IFERROR(MAXIFS(tblSub[Timestamp],tblSub[Sender email],[@Email]),"")` → format `yyyy-mm-dd hh:mm`; show "" when 0:
  `=LET(t,MAXIFS(tblSub[Timestamp],tblSub[Sender email],[@Email]),IF(t=0,"",t))`
- Helper key: `=IF([@[Last update]]="","",XLOOKUP(1,(tblSub[Sender email]=[@Email])*(tblSub[Timestamp]=[@[Last update]]),tblSub[Row ID]))` (hidden column I "Latest row")
- C2 `=IF([@[Latest row]]<>"",XLOOKUP([@[Latest row]],tblSub[Row ID],tblSub[Consent]),IF([@[Opted out (manual)]]="yes","Not shared","Unknown"))`
- D2 `=IF([@[Latest row]]="",IF([@[Opted out (manual)]]="yes","Not shared","Not started"),LET(s,XLOOKUP([@[Latest row]],tblSub[Row ID],tblSub[Stage]),IF(s="final","Finished","In block "&SUBSTITUTE(s,"block-",""))))`
- E2 `=IF([@[Latest row]]="","",XLOOKUP([@[Latest row]],tblSub[Row ID],tblSub[Blocks count]))`
- F2 `=IF([@[Latest row]]="","",XLOOKUP([@[Latest row]],tblSub[Row ID],tblSub[Help needed]))`
- J2 `=IF(COUNTIF(tblSub[Sender email],[@Email])>0,"yes",IF([@[Skills installed (manual)]]<>"",[@[Skills installed (manual)]],"unknown"))`
  (any update, the first being block-1, implies the skills are installed)

## Sheet 2 — Submissions (table `tblSub`), one row per received update
| Header | Source |
|---|---|
| Row ID | Sequential integer |
| Received | Mail received time |
| Sender email | Mail sender (lower-case) |
| Workshop ID, Attendee name, Stage, Timestamp, Consent | Contract fields |
| Blocks completed | Text, e.g. `1, 2, 3` |
| Blocks count | `=IF([@[Blocks completed]]="",0,LEN([@[Blocks completed]])-LEN(SUBSTITUTE([@[Blocks completed]],",",""))+1)` |
| Outputs | Text list (share-detail only) |
| Outputs count | `=IF([@Outputs]="","",LEN([@Outputs])-LEN(SUBSTITUTE([@Outputs],",",""))+1)` |
| Time saved bands | Text list |
| Time saved (min) | Number from the block, or band-midpoint sum when only bands were sent; blank otherwise |
| Usefulness (1–5) | Number or blank |
| Confidence before, Confidence after | Number or blank |
| Automations | Number or blank |
| Showcase, Showcase preference | Text or blank |
| Delegation commitments | Number or blank |
| Real-world commitment | yes / no / blank |
| Help needed | yes / no |
| Feedback | Text (share-detail only) |
| Latest? | `=IF([@Timestamp]=MAXIFS([Timestamp],[Sender email],[@[Sender email]]),"yes","no")` |
| Parse status | ok · parse error |

Fields not permitted by the row's consent level stay **blank** (never 0).
Unmatched senders are **not** written here; list them on Summary under "Unmatched senders" (sender + subject only).

## Sheet 3 — Summary (KPIs from latest rows only)
Let `L` = `tblSub[Latest?]="yes"`.
| KPI | Formula |
|---|---|
| Invited | `=ROWS(tblRoster[Email])` |
| Started | `=COUNTIFS(tblRoster[Status],"<>Not started",tblRoster[Status],"<>Not shared")` |
| Finished | `=COUNTIF(tblRoster[Status],"Finished")` |
| Help needed now | `=COUNTIF(tblRoster[Help needed],"yes")` |
| Skills installed (yes / unknown / no) | `=COUNTIF(tblRoster[Skills installed?],"yes")` etc. |
| Avg usefulness (self-rated) | `=IFERROR(AVERAGEIFS(tblSub[Usefulness (1–5)],tblSub[Latest?],"yes"),"—")` |
| n reporting usefulness | `=COUNTIFS(tblSub[Latest?],"yes",tblSub[Usefulness (1–5)],"<>")` |
| Total time saved, min (own estimates) | `=SUMIFS(tblSub[Time saved (min)],tblSub[Latest?],"yes")` |
| Avg time saved per reporter | `=IFERROR(AVERAGEIFS(tblSub[Time saved (min)],tblSub[Latest?],"yes"),"—")` |
| Outputs produced | `=SUMIFS(tblSub[Outputs count],tblSub[Latest?],"yes")` |
| Automations set up | `=SUMIFS(tblSub[Automations],tblSub[Latest?],"yes")` |
| Showcase: refreshed / reimagined / both / none | `=COUNTIFS(tblSub[Latest?],"yes",tblSub[Showcase],"refreshed")` etc. |
| Preference: refreshed / reimagined / undecided | same pattern on `Showcase preference` |
| Avg confidence before / after | `AVERAGEIFS` on latest rows, `IFERROR(...,"—")` |
| Delegation commitments | `=SUMIFS(tblSub[Delegation commitments],tblSub[Latest?],"yes")` |
| Real-world commitments | `=COUNTIFS(tblSub[Latest?],"yes",tblSub[Real-world commitment],"yes")` |
| Usefulness distribution 1–5 | `=COUNTIFS(tblSub[Latest?],"yes",tblSub[Usefulness (1–5)],k)` for k=1..5 |

Charts (native Excel): Participation (clustered bar: invited/started/finished), Usefulness distribution (column),
Confidence before vs after (clustered column, averages), Showcase split (bar). No per-person chart, no sort by any
individual value.

## Sheet 4 — About
- What each field means (copy the contract field list with one-line definitions).
- Consent rule: share-detail = all fields; share-progress-only = progress fields only; not sharing = no data.
- **All estimates and ratings are self-reported by each attendee.** They describe the workshop experience, not job
  performance; do not use them to compare people.
- Workshop ID, data contract version (`cowork-workshop-data v1`), last refreshed time (host timezone).
- Routing: attendees email updates to the host; nobody but the host writes to this workbook.
