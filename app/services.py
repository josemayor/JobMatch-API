def calculate_match(
        required_skills: list[str],
        candidate_skills: list[str]
) -> tuple[float, list[str], list[str]]:

    candidate_set = {
        skill.strip().lower() for skill in candidate_skills
    }

    matched = []
    missing = []
    seen = set()

    for skill in required_skills:
        normalized = skill.strip().lower()

        if normalized in seen:
            continue

        seen.add(normalized)

        if normalized in candidate_set:
            matched.append(skill)
        else:
            missing.append(skill)

    total = len(matched) + len(missing)
    score = round(len(matched) / total * 100, 2) if total else 0.0

    return score, matched, missing
