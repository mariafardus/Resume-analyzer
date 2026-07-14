CATEGORY_PROJECT_MAP = {
    "Data": "Build a small analytics dashboard or prediction model",
    "Programming": "Create a portfolio project and publish it on GitHub",
    "Business": "Develop a case-study presentation using the skill",
    "Design": "Create a visual portfolio piece using the skill",
    "General": "Practice the skill in a guided mini-project",
}


def build_career_roadmap(missing_skill_details):
    roadmap = []
    for i, item in enumerate(missing_skill_details, start=1):
        roadmap.append({
            "Step": i,
            "Action": f"Improve {item['Skill']}",
            "Priority": item["Priority"],
            "Reason": item["Reason"],
        })
    return roadmap


def build_course_recommendations(missing_skill_details):
    rows = []
    for item in missing_skill_details:
        rows.append({
            "Skill": item["Skill"],
            "Course": f"Foundations of {item['Skill']}",
            "Priority": item["Priority"],
        })
    return rows


def build_project_recommendations(missing_skill_details):
    rows = []
    for item in missing_skill_details:
        category = item.get("Category", "General")
        project = CATEGORY_PROJECT_MAP.get(category, CATEGORY_PROJECT_MAP["General"])
        rows.append({
            "Skill": item["Skill"],
            "Project": project,
            "Priority": item["Priority"],
        })
    return rows