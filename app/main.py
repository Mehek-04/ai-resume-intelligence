from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
import fitz
from app.analyzer import analyze_resume

app = FastAPI(title="AI Resume Intelligence", version="1.0.0")
app.mount("/static", StaticFiles(directory="static"), name="static")

class AnalyzeRequest(BaseModel):
    resume_text: str = Field(min_length=1, max_length=100_000)
    job_description: str = Field(min_length=1, max_length=50_000)

@app.get("/", response_class=HTMLResponse)
def home():
    with open("static/index.html", encoding="utf-8") as page:
        return page.read()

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
async def analyze_pdf(file: UploadFile = File(...), job_description: str = Form(...)):
    if file.content_type != "application/pdf" and not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(status_code=415, detail="Please upload a PDF file.")
    raw = await file.read()
    if len(raw) > 5 * 1024 * 1024:
        raise HTTPException(status_code=413, detail="PDF must be 5 MB or smaller.")
    try:
        with fitz.open(stream=raw, filetype="pdf") as document:
            resume_text = "\\n".join(page.get_text() for page in document)
    except Exception as exc:
        raise HTTPException(status_code=400, detail="The PDF could not be read.") from exc
    if not resume_text.strip():
        raise HTTPException(status_code=400, detail="No selectable text found. Paste resume text instead.")
    try:
        return analyze_resume(resume_text, job_description)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
