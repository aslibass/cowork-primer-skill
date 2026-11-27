"""Build the fictitious Contoso backup assets for the Cowork exec session.

Creates assets/sample-sales-data.xlsx and assets/sample-last-quarter-report.pptx from ONE
deterministic dataset, so the Q2 figures in the deck always match the workbook.
Usage: python scripts/build_sample_assets.py [output_dir]   (default: ../assets next to this script)
Requires: openpyxl, python-pptx. All data is fictitious sample data.
"""
import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.util import Inches, Pt

QUARTERS = ["Q1 FY26", "Q2 FY26", "Q3 FY26", "Q4 FY26"]
REGIONS = ["North America", "EMEA", "APAC", "Latin America"]
PRODUCTS = ["Cloud Suite", "Devices", "Services"]
# Base quarterly revenue ($k) per region x product, then a fixed growth index per quarter.
BASE = {
    "North America": {"Cloud Suite": 4200, "Devices": 2600, "Services": 1500},
    "EMEA": {"Cloud Suite": 3100, "Devices": 2100, "Services": 1200},
    "APAC": {"Cloud Suite": 2300, "Devices": 1900, "Services": 700},
    "Latin America": {"Cloud Suite": 900, "Devices": 800, "Services": 300},
}
GROWTH = {"Q1 FY26": 1.00, "Q2 FY26": 1.04, "Q3 FY26": 1.09, "Q4 FY26": 1.15}
REGION_TILT = {"North America": 1.00, "EMEA": 0.98, "APAC": 1.05, "Latin America": 0.93}
MARGIN = {"Cloud Suite": 0.62, "Devices": 0.21, "Services": 0.38}
TARGET_UPLIFT = 1.05
PIPELINE_MULT = {"Cloud Suite": 2.8, "Devices": 1.9, "Services": 2.2}


def rows():
    out = []
    for q in QUARTERS:
        for r in REGIONS:
            for p in PRODUCTS:
                rev = round(BASE[r][p] * GROWTH[q] * (REGION_TILT[r] if q != "Q1 FY26" else 1.0))
                tgt = round(BASE[r][p] * GROWTH[q] * TARGET_UPLIFT)
                margin = round(MARGIN[p] + (0.01 if r == "North America" else 0.0) - (0.02 if r == "Latin America" else 0.0), 3)
                pipe = round(rev * PIPELINE_MULT[p])
                out.append([q, r, p, rev, tgt, margin, pipe])
    return out


def build_xlsx(path, data):
    wb = Workbook()
    readme = wb.active
    readme.title = "README"
    for line in [
        "Contoso sample sales data — FICTITIOUS SAMPLE DATA for Cowork training only.",
        "Contoso is a fictitious company. No figure relates to any real organisation.",
        "Sheets: Data (4 quarters x 4 regions x 3 product lines), Summary (live formulas).",
        "Units: revenue, target and pipeline in $ thousands; margin as % of revenue.",
    ]:
        readme.append([line])
    readme["A1"].font = Font(bold=True, size=13)
    readme.column_dimensions["A"].width = 90

    ws = wb.create_sheet("Data")
    hdr = ["Quarter", "Region", "Product line", "Revenue ($k)", "Target ($k)", "Gross margin %", "Pipeline ($k)"]
    ws.append(hdr)
    for row in data:
        ws.append(row)
    n = len(data) + 1
    tab = Table(displayName="SalesData", ref=f"A1:G{n}")
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)
    for c in "DEG":
        for i in range(2, n + 1):
            ws[f"{c}{i}"].number_format = "#,##0"
    for i in range(2, n + 1):
        ws[f"F{i}"].number_format = "0.0%"
    for col, w in zip("ABCDEFG", [11, 16, 14, 13, 12, 15, 14]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "A2"

    sm = wb.create_sheet("Summary")
    sm.append(["Quarter", "Revenue ($k)", "Target ($k)", "vs Target %", "Pipeline ($k)"])
    for i, q in enumerate(QUARTERS, start=2):
        sm.append([
            q,
            f'=SUMIFS(SalesData[Revenue ($k)],SalesData[Quarter],A{i})',
            f'=SUMIFS(SalesData[Target ($k)],SalesData[Quarter],A{i})',
            f"=B{i}/C{i}-1",
            f'=SUMIFS(SalesData[Pipeline ($k)],SalesData[Quarter],A{i})',
        ])
        for c in "BCE":
            sm[f"{c}{i}"].number_format = "#,##0"
        sm[f"D{i}"].number_format = "0.0%"
    fill = PatternFill("solid", fgColor="1F3864")
    for cell in sm[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = fill
        cell.alignment = Alignment(horizontal="center")
    for col, w in zip("ABCDE", [12, 14, 14, 13, 15]):
        sm.column_dimensions[col].width = w
    sm.freeze_panes = "A2"
    chart = BarChart()
    chart.title = "Revenue vs target by quarter ($k)"
    chart.add_data(Reference(sm, min_col=2, min_row=1, max_col=3, max_row=5), titles_from_data=True)
    chart.set_categories(Reference(sm, min_col=1, min_row=2, max_row=5))
    sm.add_chart(chart, "G2")
    wb.save(path)


def build_pptx(path, data):
    q2 = [r for r in data if r[0] == "Q2 FY26"]
    prs = Presentation()  # default 4:3 template on purpose: deliberately dated look

    def title_slide(title, sub):
        s = prs.slides.add_slide(prs.slide_layouts[0])
        s.shapes.title.text = title
        s.placeholders[1].text = sub

    def bullets(title, items):
        s = prs.slides.add_slide(prs.slide_layouts[1])
        s.shapes.title.text = title
        tf = s.placeholders[1].text_frame
        tf.text = items[0]
        for it in items[1:]:
            tf.add_paragraph().text = it

    def table_slide(title, header, body):
        s = prs.slides.add_slide(prs.slide_layouts[5])
        s.shapes.title.text = title
        tbl = s.shapes.add_table(len(body) + 1, len(header), Inches(0.4), Inches(1.6), Inches(9.2), Inches(0.4) * (len(body) + 1)).table
        for j, h in enumerate(header):
            tbl.cell(0, j).text = h
        for i, row in enumerate(body, start=1):
            for j, v in enumerate(row):
                tbl.cell(i, j).text = v
                tbl.cell(i, j).text_frame.paragraphs[0].font.size = Pt(12)

    def chart_slide(title, cats, series, kind=XL_CHART_TYPE.COLUMN_CLUSTERED):
        s = prs.slides.add_slide(prs.slide_layouts[5])
        s.shapes.title.text = title
        cd = CategoryChartData()
        cd.categories = cats
        for name, vals in series:
            cd.add_series(name, vals)
        s.shapes.add_chart(kind, Inches(0.6), Inches(1.6), Inches(8.8), Inches(5.2), cd)

    rev = sum(r[3] for r in q2)
    tgt = sum(r[4] for r in q2)
    pipe = sum(r[6] for r in q2)
    gm = sum(r[3] * r[5] for r in q2) / rev
    by_region = {g: (sum(r[3] for r in q2 if r[1] == g), sum(r[4] for r in q2 if r[1] == g)) for g in REGIONS}
    by_product = {p: sum(r[3] for r in q2 if r[2] == p) for p in PRODUCTS}

    title_slide("Q2 Sales Review", "Contoso — FICTITIOUS SAMPLE DATA — for Cowork training only")
    bullets("Agenda", ["Overview", "Revenue by region", "Revenue by product line", "Pipeline", "Next steps"])
    bullets("Overview", [
        f"Revenue: ${rev:,}k",
        f"Target: ${tgt:,}k ({(rev / tgt - 1) * 100:+.1f}% vs target)",
        f"Gross margin: {gm * 100:.1f}%",
        f"Pipeline: ${pipe:,}k",
    ])
    table_slide("Revenue by region ($k)", ["Region", "Revenue", "Target", "vs Target"],
                [[g, f"{a:,}", f"{b:,}", f"{(a / b - 1) * 100:+.1f}%"] for g, (a, b) in by_region.items()])
    chart_slide("Revenue by region ($k)", REGIONS,
                [("Revenue", [by_region[g][0] for g in REGIONS]), ("Target", [by_region[g][1] for g in REGIONS])])
    chart_slide("Revenue by product line ($k)", PRODUCTS, [("Revenue", [by_product[p] for p in PRODUCTS])], XL_CHART_TYPE.PIE)
    table_slide("Pipeline by region ($k)", ["Region", "Pipeline"],
                [[g, f"{sum(r[6] for r in q2 if r[1] == g):,}"] for g in REGIONS])
    bullets("Next steps", ["Continue to drive growth in all regions", "Review pipeline", "Questions?"])
    prs.save(path)


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(parents=True, exist_ok=True)
    data = rows()
    build_xlsx(out / "sample-sales-data.xlsx", data)
    build_pptx(out / "sample-last-quarter-report.pptx", data)
    print(f"Wrote {out / 'sample-sales-data.xlsx'} and {out / 'sample-last-quarter-report.pptx'}")


if __name__ == "__main__":
    main()
