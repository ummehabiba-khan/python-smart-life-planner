from pathlib import Path
from datetime import datetime
import json, uuid
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

class PDFReportGenerator:
    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)
        self.config_path = self.base_dir / "config/developer.json"

    def developer(self):
        try:
            data = json.loads(self.config_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            data = {}
        return {k: str(data.get(k) or "Not configured") for k in
                ("developer_name", "github_username", "email")}

    def _build(self, filename, title, rows, sections=None):
        reports = self.base_dir / "reports"
        reports.mkdir(parents=True, exist_ok=True)
        path = reports / filename
        if path.exists():
            path = reports / f"{path.stem}_{uuid.uuid4().hex[:6]}{path.suffix}"
        styles = getSampleStyleSheet()
        story = [Paragraph("Smart Life Planner", styles["Title"]), Paragraph(title, styles["Heading1"]),
                 Paragraph(f"Report ID: {uuid.uuid4().hex[:12]} | Generated: {datetime.now():%Y-%m-%d %H:%M}",
                           styles["Normal"]), Spacer(1, 8*mm)]
        for heading, data in rows:
            story.append(Paragraph(heading, styles["Heading2"]))
            table = Table(data, repeatRows=1, hAlign="LEFT", colWidths=None)
            table.setStyle(TableStyle([
                ("BACKGROUND",(0,0),(-1,0),colors.HexColor("#24476B")),
                ("TEXTCOLOR",(0,0),(-1,0),colors.white),("GRID",(0,0),(-1,-1),.4,colors.grey),
                ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#EEF3F8")]),
                ("PADDING",(0,0),(-1,-1),6),("VALIGN",(0,0),(-1,-1),"MIDDLE")
            ]))
            story.extend([table, Spacer(1, 5*mm)])
        dev = self.developer()
        def footer(canvas, doc):
            canvas.saveState()
            canvas.setFont("Helvetica", 8)
            canvas.drawString(18*mm, 10*mm,
                f"{dev['developer_name']} | GitHub: {dev['github_username']} | {dev['email']}")
            canvas.drawRightString(195*mm, 10*mm, f"Page {doc.page}")
            canvas.restoreState()
        SimpleDocTemplate(str(path), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm,
                          topMargin=18*mm, bottomMargin=20*mm).build(story, onFirstPage=footer, onLaterPages=footer)
        return path

    def trip_pdf(self, plan, itinerary):
        if not plan.confirmed:
            raise ValueError("PDF is available only after trip confirmation.")
        c = plan.costs
        rows = [
            ("Trip details", [["Field","Value"],["Destination",plan.destination],["Departure city",plan.departure_city],
             ["Travellers",str(plan.travellers)],["Days / Nights",f"{plan.days} / {plan.nights}"],
             ["Travel category",plan.travel_category],["Transport / Stay",f"{plan.transportation} / {plan.accommodation}"]]),
            ("Cost breakdown", [["Expense","Estimated amount (PKR)"],["Transportation",f"{c['transportation']:,.2f}"],
             ["Accommodation",f"{c['accommodation']:,.2f}"],["Food",f"{c['food']:,.2f}"],
             ["Activities & miscellaneous",f"{c['activities_misc']:,.2f}"],["Emergency allowance",f"{c['emergency']:,.2f}"],
             ["TOTAL",f"{c['total']:,.2f}"],["Cost per person",f"{c['per_person']:,.2f}"],
             ["Available budget",f"{plan.budget:,.2f}"],["Status",plan.feasibility["status"]],
             ["Remaining / shortage",f"{plan.feasibility['balance']-plan.feasibility['shortage']:,.2f}"]]),
            ("Day-wise itinerary", [["Day","Plan"]] + [[str(i+1), line] for i,line in enumerate(itinerary)])
        ]
        return self._build("trip_report.pdf","Pakistan Trip Plan",rows)

    def budget_pdf(self, budget, summary):
        data = [["Category","Planned (PKR)","Actual (PKR)","Difference (PKR)"]]
        for cat, planned in budget.planned.items():
            actual = summary["actual_by_category"].get(cat,0)
            data.append([cat,f"{planned:,.2f}",f"{actual:,.2f}",f"{planned-actual:,.2f}"])
        data.extend([["TOTAL",f"{summary['planned_total']:,.2f}",f"{summary['actual_total']:,.2f}",
                      f"{summary['planned_total']-summary['actual_total']:,.2f}"]])
        rows = [("Budget details", [["Month",budget.month],["Type",budget.budget_type],
                 ["Available amount (PKR)",f"{budget.available_amount:,.2f}"]]),
                ("Category-wise report",data),
                ("Summary", [["Metric","Value"],["Remaining balance",f"{summary['remaining_balance']:,.2f}"],
                 ["Savings",f"{summary['savings']:,.2f}"],["Savings percentage",f"{summary['savings_percentage']:.2f}%"],
                 ["Unallocated",f"{summary['unallocated']:,.2f}"],
                 ["Overspending categories",", ".join(summary["overspending_categories"]) or "None"],
                 ["Overall overspending",str(summary["overall_overspending"])]])]
        return self._build("monthly_budget_report.pdf","Monthly Financial Report",rows)
