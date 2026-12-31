import io

import fitz
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def make_pdf(text: str) -> bytes:
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), text)
    data = document.tobytes()
    document.close()
    return data


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_analyze_endpoint_returns_keyword_report():
    response = client.post(
        "/api/analyze",
        json={
            "resume_text": "Python SQL FastAPI",
            "job_description": "Python developer with SQL and FastAPI",
        },
    )
    assert response.status_code == 200
    assert response.json()["score"] == 100


def test_analyze_rejects_blank_resume():
    response = client.post(
        "/api/analyze",
        json={"resume_text": " ", "job_description": "Python developer"},
    )
    assert response.status_code == 422


def test_pdf_endpoint_extracts_and_analyzes_text():
    response = client.post(
        "/api/analyze/pdf",
        data={"job_description": "Python SQL"},
        files={"file": ("resume.pdf", make_pdf("Python SQL"), "application/pdf")},
    )
    assert response.status_code == 200
    assert response.json()["score"] == 100


def test_pdf_endpoint_rejects_non_pdf_filename():
    response = client.post(
        "/api/analyze/pdf",
        data={"job_description": "Python SQL"},
        files={"file": ("resume.txt", b"Python SQL", "text/plain")},
    )
    assert response.status_code == 415


def test_pdf_endpoint_rejects_invalid_pdf_content():
    response = client.post(
        "/api/analyze/pdf",
        data={"job_description": "Python SQL"},
        files={"file": ("resume.pdf", b"not a pdf", "application/pdf")},
    )
    assert response.status_code == 400


def test_pdf_endpoint_rejects_oversized_upload():
    response = client.post(
        "/api/analyze/pdf",
        data={"job_description": "Python SQL"},
        files={"file": ("resume.pdf", b"%PDF-" + b"x" * (5 * 1024 * 1024), "application/pdf")},
    )
    assert response.status_code == 413
