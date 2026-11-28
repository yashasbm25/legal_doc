
import json

from app.models.llm_engine import LLMEngine
from app.models.schemas import LegalAnalysis


class AnalysisService:

    def __init__(self):
        self.llm = LLMEngine()

    def analyze(self, document_text: str) -> dict:

        prompt = f"""
Analyze this legal document.

Extract:
- case_number
- court_name
- judge_name
- petitioner
- respondent
- judgment_date
- case_summary
- important_points

Rules:
- Use only document information.
- Use null for unavailable fields.
- Do not invent facts.
- Return valid JSON only.
- Never guess names, dates, or case details.
- If the judge's name is not explicitly mentioned, return null.
- Every extracted fact must be supported by the document.
- Do not use outside knowledge.

JSON format:
{{
    "case_number": null,
    "court_name": null,
    "judge_name": null,
    "petitioner": null,
    "respondent": null,
    "judgment_date": null,
    "case_summary": "",
    "important_points": []
}}

DOCUMENT:
{document_text[:12000]}
"""

        response = self.llm.generate(prompt)

        # Extract JSON from model response
        start = response.find("{")
        end = response.rfind("}")

        if start == -1 or end == -1:
            raise ValueError("Model did not return JSON.")

        result = json.loads(response[start:end + 1])
        if result.get("case_summary") is None:
           result["case_summary"] = "Summary unavailable"

        validated = LegalAnalysis(**result)

        return validated.model_dump()
