import pytest

from pydantic import ValidationError
from app.models.schemas import LegalAnalysis


def test_valid_legal_analysis():

    result = LegalAnalysis(
        case_number="123/2026",
        court_name="Supreme Court of India",
        case_summary="A sample legal summary.",
        important_points=["Point one"]
    )

    assert result.case_number == "123/2026"
    assert result.court_name == "Supreme Court of India"


def test_missing_summary():

    with pytest.raises(ValidationError):

        LegalAnalysis(
            case_number="123/2026"
        )