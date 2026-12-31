# AI Resume Intelligence

A privacy-first resume analysis app built with **FastAPI**, **Python**, and a responsive browser interface. Compare resume text with a job description and receive an explainable keyword-alignment report.

## Features
- Paste resume text or upload a text-based PDF (maximum 5 MB)
- Extract PDF text in memory
- Highlight matched and potentially missing job-description keywords
- Explainable keyword coverage score
- No database and no persistent resume storage

## Stack
Python 3.11+, FastAPI, PyMuPDF, Pydantic, vanilla HTML/CSS/JavaScript, pytest.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000.

## API
- `GET /api/health`
- `POST /api/analyze` with JSON fields `resume_text` and `job_description`
- `POST /api/analyze/pdf` with a PDF file and `job_description`

## Tests
Run `pytest`.

## Scoring and responsible use
The score is the percentage of selected job-description keywords found in the resume. This is a simple wording match, not a measure of candidate quality or a hiring recommendation. Equivalent skills may be expressed differently, so review results manually and never use this app as the sole basis for hiring decisions.

## Deployment
Deploy to a Python-compatible host. Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`.
