from pydantic import BaseModel, Field
from typing import Optional, List


class LegalAnalysis(BaseModel):

    case_number: Optional[str] = None

    court_name: Optional[str] = None

    judge_name: Optional[str] = None

    petitioner: Optional[str] = None

    respondent: Optional[str] = None

    judgment_date: Optional[str] = None

    case_summary: str = Field(
    ...,
    description="Concise summary of the document"
    )
    important_points: List[str] = Field(default_factory=list)

    disclaimer: str = (
        "AI-generated analysis. "
        "Verify all details against the original document."
    )