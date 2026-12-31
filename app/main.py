from pathlib import Path

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import fitz

from app.analyzer import analyze_resume

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"
MAX_PDF_BYTES = 5 * 1024 * 1024
MAX_JOB_DESCRIPTION_CHARS = 50_000

app = FastAPI(title="AI Resume Intelligence", version="1.1.1")
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


class AnalyzeRequest(BaseModel):
    resume_text: str = Field(min_length=1, max_length=100_000)
    job_description: str = Field(min_length=1, max_length=MAX_JOB_DESCRIPTION_CHARS)


@app.get("/", response_class=HTMLResponse)
def home():
    return (STATIC_DIR / "index.html").read_text(encoding="utf-8")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "ai-resume-intelligence"}


@app.post("/api/analyze")
def analyze(payload: AnalyzeRequest):
    try:
        return analyze_resume(payload.resume_text, payload.job_description)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.post("/api/analyze/pdf")
async def analyze_pdf(
    file: UploadFile = File(...),
    job_description: str = Form(..., min_length=1, max_length=MAX_JOB_DESCRIPTION_CHARS),
):
    try:
        filename = (file.filename or "").lower()
        if not filename.endswith(".pdf"):
            raise HTTPException(status_code=415, detail="Please upload a PDF file.")

        # Bound the amount read by the route and reject files over the documented limit.
        raw = await file.read(MAX_PDF_BYTES + 1)
        if len(raw) > MAX_PDF_BYTES:
            raise HTTPException(status_code=413, detail="PDF must be 5 MB or smaller.")
        if not raw.startswith(b"%PDF-"):
            raise HTTPException(status_code=400, detail="The uploaded file is not a valid PDF.")

        try:
            with fitz.open(stream=raw, filetype="pdf") as document:
                resume_text = "\\n".join(page.get_text() for page in document)
        except Exception as exc:
            raise HTTPException(status_code=400, detail="The PDF could not be read.") from exc

        if not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No selectable text found. Paste resume text instead.",
            )
        try:
            return analyze_resume(resume_text, job_description)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
    finally:
        await file.close()
