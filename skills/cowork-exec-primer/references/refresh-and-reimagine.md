# Refresh & Reimagine — current data + last report → two versions side by side

Open this file when the exec picks Refresh & Reimagine as the hero task (Block 3), as a Level 3 challenge, or
when they say "refresh my report", "update last month's report with this data", "reimagine my report" or "show
me what Cowork can do with my deck". Inputs: **(a)** an Excel file with current data, **(b)** the previous
report (PowerPoint, Word or PDF). Outputs: **Version A "Refreshed"** (same template, new data) and **Version B
"Reimagined"** (a new PowerPoint deck **and** a polished Excel workbook).

## Inputs and edge cases
- Ask the exec to attach both files with the **+** button, or pick them from OneDrive/SharePoint. Read attachments from the conversation's uploaded files and OneDrive/SharePoint files with the file-reading tool available (e.g. ReadFileContent).
- **Only the Excel:** build Version B only; offer Version A when they add the old report.
- **Several periods in the workbook:** confirm which period to report (one question) before building; never mix periods.
- **Only the old report:** ask for the data file; never refresh with guessed numbers.
- **A file can't be read** (protected, corrupted, scanned without text): say which one, ask for a re-attach or a different format. Never invent contents.
- **Brand:** look for an organisation brand kit or template (e.g. GetBrandKits / GetBrandKit, GetOrgTemplateLibrary). Use it for Version B when found and say which one; otherwise say "no brand kit found — used a neutral executive palette". Version A always keeps the old report's own branding.
- **Sensitivity labels:** carry the old report's label onto Version A; give Version B the same (or stricter) label. Ask if unsure.
- Build files with the `pptx`, `docx` and `xlsx` skills into the exec's OneDrive. Nothing is sent or shared.

## Order of work (parallel habit)
0. In a first session, start by about **minute 10** (end of Block 1) so both build while the quick wins run.
1. Start **Version B** first (the longer build), then **Version A** straight away so both run in parallel. Tell the exec: "Both are running — you can work on something else; I'll tell you when they're ready."
2. Pre-fill both prompts from the profile when one exists (audience, length, style, file type, things to avoid), and add the `Personalised using:` line under the results.

## Prompt — Version A "Refreshed" (ready to paste)
> "Refresh [the attached / OneDrive: report name] with the data in [attached workbook / sheet name] for
> [period]. **Outcome:** the same report, updated. Keep the old template exactly: same structure, section order,
> slide/page layout, chart types, branding, terminology and tone; change only numbers, charts, commentary and
> dates. **Sources:** only the workbook and the old report. **Audience:** [board / exec team / leadership]. **Format:**
> [PowerPoint / Word], same length as before, plus a one-page change summary: every figure that moved materially
> (more than [5]% or [threshold]) with ▲/▼ and old → new; anything the new data can't support marked
> **[Needs input]** (never invented); and new data the old template doesn't cover. **By:** [time]."

## Prompt — Version B "Reimagined" (ready to paste)
> "Using [attached workbook] (and [the old report] for context only), create a new executive [board / leadership]
> pack for [audience] on [period]. **Outcome:** show what a best-in-class version looks like. **Storyline:**
> answer first, 3–5 key messages, headline-style 'so what' titles. **Format:** (1) a PowerPoint deck of [8–12]
> slides: exec summary slide, KPI tiles, one message per slide with the right chart type, callouts, appendix for
> detail, speaker notes on every slide; (2) an Excel workbook: dashboard sheet with KPIs and charts, clean data
> tables with live formulas, consistent number formats, freeze panes, named tables, and a notes & assumptions
> sheet. Use [our brand kit / template, if available]. Mark any gap **[Needs input]**. **By:** [time]."

## Version B design checklist
- **Storyline:** exec summary first; 3–5 key messages; every title is a full-sentence "so what" (e.g. "Q3 revenue beat plan by 6%, driven by EMEA"), not a label ("Revenue").
- **Design system:** one palette (brand kit if available; else navy/grey + one accent colour), two fonts at most, consistent sizes, generous whitespace, shapes aligned to one grid, nothing off-slide.
- **Chart selection:** trend → line; comparison → bar (sorted); part of whole → stacked bar (pie only for ≤3 parts); plan vs actual → bullet or bar with target marker; bridge/variance → waterfall. Start value axes at zero for bars; label the units; highlight the one series the message is about.
- **KPI tiles:** 3–5 numbers, each with period, vs plan/prior, and ▲/▼ colour coded.
- **Callouts:** one per chart, stating the insight in ≤12 words.
- **Speaker notes:** 3–5 bullets per slide: what to say, the number to stress, the likely question.
- **Appendix:** data tables and method notes, so the main story stays short.
- **Excel dashboard standards:** Dashboard sheet first (KPIs + 2–4 charts); data as named Excel tables; every derived value a live formula (no hard-coded results); consistent number formats (currency, %, thousands); frozen header rows; sized columns; filled header band; Notes & Assumptions sheet (source file, date, definitions, [Needs input] list).

## Fallbacks (say so plainly)
- **Version B slow or failed:** deliver the deck first; offer the workbook as a follow-up, or set up a scheduled task to finish it and email the link to the exec only.
- **Version A failed:** deliver the change summary only (material moves, [Needs input], uncovered data).
- **Both failed:** say what failed, switch to the backup assets (`assets/sample-sales-data.xlsx`, `assets/sample-last-quarter-report.pptx`) or the hero deliverable.

## Side-by-side review (after both are delivered)
1. **Accuracy check:** pick three key numbers and trace each to the cell in the Excel source, in both versions.
2. **"Which would you send to the board, and why?"** (one multiple-choice question, e.g. AskUserQuestion: Refreshed · Reimagined · A mix · Neither yet).
3. **One refinement round** on the chosen version, with specific feedback.
4. **Time-saved question** for each version (exec's own estimate).
5. **Feed the learning loop at the end of the session (never mid-task):** propose what the choice says, e.g. "Prefers the reimagined style for board packs" or "Board expects the existing template". Written only if the exec accepts it.
6. **Checkpoint:** What you just practised: grounding in your own data, two-track delegation and design-led storytelling. / Why it matters for your week: [their next recurring report]. / Next: [next block or challenge].

## What to check (both versions)
- [ ] Every number traced to the source workbook (not to the old report, not estimated)
- [ ] Chart scales, axis labels, units and periods correct; no truncated axes on bars
- [ ] No orphan template text (old dates, old quarter names, "[Click to add]", previous commentary)
- [ ] [Needs input] items listed, not filled with guesses
- [ ] Brand compliance: colours, fonts, logo placement (Version A = old report; Version B = brand kit or stated neutral palette)
- [ ] Sensitivity label carried over
- [ ] Files saved to the exec's OneDrive only; nothing sent or shared

## Recap line
"**What you built: Refreshed vs Reimagined** — [Version A link] · [Version B deck link] · [Version B workbook link]; you chose [version] because [reason]."
