def test_trip_pdf_requires_confirmation(base,planner):
    from pdf.pdf_generator import PDFReportGenerator
    import pytest
    p=planner.create_plan(100000,2,"Murree","Lahore",2,1)
    with pytest.raises(ValueError): PDFReportGenerator(base).trip_pdf(p,[])
def test_monthly_pdf_created(base,manager):
    from pdf.pdf_generator import PDFReportGenerator
    b=manager.create_budget("December 2026","Home & Kitchen",100000)
    path=PDFReportGenerator(base).budget_pdf(b,manager.summary(b))
    assert path.exists() and path.stat().st_size>0
