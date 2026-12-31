import pytest
from app.analyzer import analyze_resume, extract_keywords

def test_keyword_match_is_case_insensitive():
    result = analyze_resume("Python SQL FastAPI", "Python developer with SQL and FastAPI")
    assert result["score"] == 100
    assert set(result["matched_keywords"]) == {"python", "sql", "fastapi"}

def test_missing_keywords_are_reported():
    result = analyze_resume("Python developer", "Python, Docker and Kubernetes")
    assert "python" in result["matched_keywords"]
    assert "docker" in result["missing_keywords"]

def test_empty_input_rejected():
    with pytest.raises(ValueError):
        analyze_resume("", "Python developer")

def test_common_words_excluded():
    words = extract_keywords("Experience with Python and the database")
    assert "python" in words and "the" not in words
