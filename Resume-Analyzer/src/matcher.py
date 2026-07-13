from src.config import FALLBACK_SKILLS


def get_required_skills(target_role, role_skill_lookup):
    role_key = str(target_role).strip()
    if role_key in role_skill_lookup:
        return role_skill_lookup[role_key], True
    return FALLBACK_SKILLS, False


def match_skills(resume_skills, required_skills):
    resume_skill_set = set(resume_skills)
    required_skill_set = set(required_skills)

    matched_skills = sorted(resume_skill_set.intersection(required_skill_set))
    missing_skills = sorted(required_skill_set.difference(resume_skill_set))

    overlap_count = len(matched_skills)
    required_count = len(required_skills)
    overlap_ratio = overlap_count / required_count if required_count else 0.0
    coverage_score = overlap_ratio * 100

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_overlap_count": overlap_count,
        "required_skills_count": required_count,
        "skill_overlap_ratio": overlap_ratio,
        "coverage_score": coverage_score,
    }