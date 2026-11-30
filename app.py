

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from pydantic import BaseModel

from medical_vocabulary import find_possible_corrections

app = FastAPI(
    title="VoiceRad AI",
    description="Voice-first radiology documentation assistant",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent


class TextRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return FileResponse(BASE_DIR / "frontend" / "index.html")


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "application": "VoiceRad AI"
    }


@app.post("/check-terms")
def check_terms(request: TextRequest):
    suggestions = find_possible_corrections(request.text)

    return {
        "suggestions": suggestions
    }

class ReportRequest(BaseModel):
    clinical_indication: str = ""
    technique: str = ""
    findings: str = ""
    impression: str = ""


@app.post("/quality-check")
def quality_check(report: ReportRequest):
    sections = {
        "Clinical indication": report.clinical_indication,
        "Technique": report.technique,
        "Findings": report.findings,
        "Impression": report.impression
    }

    issues = []

    for section, content in sections.items():
        if not content.strip():
            issues.append(f"{section} is missing.")

    if report.impression.strip().lower() in [
        "pending radiologist interpretation.",
        "pending radiologist interpretation",
        "pending"
    ]:
        issues.append("Impression requires completion.")

    return {
        "status": "needs_review" if issues else "ready_for_radiologist_review",
        "issues": issues,
        "message": "Please review all sections before finalising."
    }
