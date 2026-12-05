from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_analyze_success():
    response = client.post(
        "/analyze",
        json={
            "job_title": "AI Engineer",
            "required_skills": [
                "Python",
                "FastAPI",
                "Docker",
                "Azure",
            ],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["job_title"] == "AI Engineer"
    assert data["match_score"] == 50.0
    assert data["matched_skills"] == ["Python", "FastAPI"]
    assert data["missing_skills"] == ["Docker", "Azure"]


def test_analyze_missing_title():
    response = client.post(
        "/analyze",
        json={
            "required_skills": ["Python"],
        },
    )

    assert response.status_code == 422


def test_analyze_empty_skills():
    response = client.post(
        "/analyze",
        json={
            "job_title": "AI Engineer",
            "required_skills": [],
        },
    )

    assert response.status_code == 422


def test_analyze_invalid_skills_type():
    response = client.post(
        "/analyze",
        json={
            "job_title": "AI Engineer",
            "required_skills": "Python",
        },
    )

    assert response.status_code == 422
