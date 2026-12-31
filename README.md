# AI Resume Intelligence

A privacy-first resume-to-job-description analysis API and browser interface built with **Python, FastAPI and PyMuPDF**. It extracts text from a PDF or accepts pasted resume text, then returns an explainable keyword-alignment report.

**Live demo:** https://ai-resume-intelligence-navy.vercel.app  
**Source:** https://github.com/Mehek-04/ai-resume-intelligence

## Product capabilities
- Accept resume text or a text-based PDF (maximum 5 MB).
- Extract PDF text in memory; resumes are not stored in a database.
- Compare resume wording with a supplied job description.
- Return matched and missing terms with a transparent keyword coverage score.
- Expose health and analysis endpoints for integration.

## Engineering highlights
- FastAPI request validation and typed API schemas.
- PDF extension, signature and size validation.
- Bounded input lengths and explicit error responses.
- Automated API tests covering health, valid analysis and invalid PDF cases.
- Separation of API logic, static interface and tests.

## API contract
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Service health |
| POST | `/api/analyze` | Analyze JSON resume text |
| POST | `/api/analyze/pdf` | Extract and analyze a PDF |

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000.

Run tests with `pytest`.

## Responsible-use boundary
The score measures selected keyword overlap only. It does not measure candidate quality, experience depth or job suitability. Different wording can describe the same skill. Results require human interpretation and must never be used as the sole basis for hiring.

## Current scope
The app is a focused analysis prototype: no user accounts, database, persistent resume storage or external AI model is used. PDF extraction works best with text-based PDFs; scanned documents require OCR, which is not currently included.

## Interview discussion
A useful design trade-off to discuss is why the service validates file size and PDF signatures before parsing, and why it avoids retaining uploaded resumes.
