
from app.document.pdf_processor import PDFProcessor
from app.services.analysis_service import AnalysisService


def test_legal_analysis():

    pdf_bytes = open("agent.pdf", "rb").read()

    text = PDFProcessor().process(pdf_bytes)

    result = AnalysisService().analyze(text)

    # Verify extracted information
    assert result["case_number"] is not None
    assert result["court_name"] == "Supreme Court of India"
    assert result["petitioner"] == "Aarav Sharma"
    assert result["judgment_date"] is not None

    # Verify hallucination prevention
    assert result["judge_name"] is None

    # Verify output structure
    assert isinstance(result["case_summary"], str)
    assert isinstance(result["important_points"], list)
