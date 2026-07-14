from src.config import MODERATE_MATCH_THRESHOLD, SCORING_WEIGHTS, STRONG_MATCH_THRESHOLD


def estimate_similarity_score(resume_text, required_skills):
    if not resume_text.strip() or not required_skills:
        return 0.0
    resume_words = set(resume_text.lower().split())
    required_words = set(" ".join(required_skills).lower().split())
    overlap = len(resume_words.intersection(required_words))
    denominator = len(required_words) if required_words else 1
    return min((overlap / denominator) * 100, 100)


def estimate_completeness_score(resume_text, resume_skills):
    length_score = min(len(resume_text.split()) / 400, 1.0) * 50
    skill_density_score = min(len(resume_skills) / 20, 1.0) * 50
    return length_score + skill_density_score


def compute_match_score(resume_text, resume_skills, required_skills, overlap_features):
    coverage_score = overlap_features["coverage_score"]
    overlap_ratio_score = overlap_features["skill_overlap_ratio"] * 100
    similarity_score = estimate_similarity_score(resume_text, required_skills)
    completeness_score = estimate_completeness_score(resume_text, resume_skills)

    final_score = (
        coverage_score * SCORING_WEIGHTS["coverage_score"]
        + overlap_ratio_score * SCORING_WEIGHTS["overlap_ratio_score"]
        + similarity_score * SCORING_WEIGHTS["similarity_score"]
        + completeness_score * SCORING_WEIGHTS["completeness_score"]
    )

    return {
        "predicted_score": round(final_score, 2),
        "coverage_score": round(coverage_score, 2),
        "overlap_ratio_score": round(overlap_ratio_score, 2),
        "similarity_score": round(similarity_score, 2),
        "completeness_score": round(completeness_score, 2),
    }


def get_match_verdict(score):
    if score >= STRONG_MATCH_THRESHOLD:
        return "Strong Match"
    if score >= MODERATE_MATCH_THRESHOLD:
        return "Moderate Match"
    return "Low Match"