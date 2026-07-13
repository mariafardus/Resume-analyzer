
def build_skill_details(matched_skills, missing_skills, match_details, metadata_df):
    metadata_lookup = {}
    if not metadata_df.empty:
        metadata_lookup = metadata_df.set_index("skill").to_dict("index")

    matched_skill_details = []
    for item in match_details:
        matched_skill_details.append({
            "Skill": item["skill"],
            "Matched By": item["matched_by"],
        })

    missing_skill_details = []
    for skill in missing_skills:
        meta = metadata_lookup.get(skill, {})
        missing_skill_details.append({
            "Skill": skill,
            "Priority": meta.get("priority", "Medium"),
            "Category": meta.get("category", "General"),
            "Reason": meta.get("reason", f"Important for the target role: {skill}"),
        })

    priority_order = {"High": 0, "Medium": 1, "Low": 2}
    missing_skill_details = sorted(
        missing_skill_details,
        key=lambda x: priority_order.get(x["Priority"], 3),
    )

    return matched_skill_details, missing_skill_details


def build_positive_factors(matched_skills):
    return [f"Has required skill: {skill}" for skill in matched_skills]


def build_negative_factors(missing_skill_details):
    return [
        f"Missing skill: {item['Skill']} ({item['Priority']} Priority)"
        for item in missing_skill_details
    ]