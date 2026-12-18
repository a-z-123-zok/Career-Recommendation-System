"""Rule-based scoring engine (NOT a trained AI model).

Score out of 100:  skills 45 | interests 25 | subjects 25 | work style 5
"""
from career_data import CAREERS

W_SKILLS, W_INTERESTS, W_SUBJECTS, W_STYLE = 45, 25, 25, 5


def score_career(career, profile):
    """Return (score, matched_skills) for one career."""
    matched = [s for s in career["skills"] if s in profile["skills"]]
    score = W_SKILLS * len(matched) / len(career["skills"])
    if any(i in career["interests"] for i in profile["interests"]):
        score += W_INTERESTS
    if profile["favorite_subject"] in career["subjects"]:
        score += 12
    if profile["strongest_subject"] in career["subjects"]:
        score += 13
    if profile["working_style"] in career["styles"]:
        score += W_STYLE
    return round(score), matched


def recommend(profile, top_n=3):
    """Rank all careers and return the top_n as a list of dictionaries."""
    results = []
    for career in CAREERS:
        score, matched = score_career(career, profile)
        results.append({"career": career, "score": score, "matched_skills": matched})
    results.sort(key=lambda r: (-r["score"], r["career"]["name"]))
    return results[:top_n]


def summarize(results):
    """Text stored in the database, e.g. 'Data Scientist (82%), AI Engineer (75%)'."""
    return ", ".join(f"{r['career']['name']} ({r['score']}%)" for r in results)
