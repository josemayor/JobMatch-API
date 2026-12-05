from app.services import calculate_match


def test_calculate_match_partial():
    score, matched, missing = calculate_match(
        required_skills=["Python", "FastAPI", "Docker"],
        candidate_skills=["Python", "FastAPI"],
    )

    assert score == 66.67
    assert matched == ["Python", "FastAPI"]
    assert missing == ["Docker"]


def test_calculate_match_all():
    score, matched, missing = calculate_match(
        required_skills=["Python", "FastAPI"],
        candidate_skills=["Python", "FastAPI", "Docker"],
    )

    assert score == 100.0
    assert matched == ["Python", "FastAPI"]
    assert missing == []


def test_calculate_match_case_insensitive():
    score, matched, missing = calculate_match(
        required_skills=["PYTHON", " fastapi "],
        candidate_skills=["python", "FastAPI"],
    )

    assert score == 100.0
    assert matched == ["PYTHON", " fastapi "]
    assert missing == []


def test_calculate_match_duplicates():
    score, matched, missing = calculate_match(
        required_skills=["Python", "python", "Docker"],
        candidate_skills=["Python"],
    )

    assert score == 50.0
    assert matched == ["Python"]
    assert missing == ["Docker"]
