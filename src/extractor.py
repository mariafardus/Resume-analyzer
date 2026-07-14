import re

from src.preprocess import normalize_text


def build_alias_lookup(skills_df, alias_df):
    lookup = {}
    for skill in skills_df["skill"].dropna().astype(str).tolist():
        lookup[skill] = [skill]

    if not alias_df.empty:
        for _, row in alias_df.iterrows():
            canonical = str(row["canonical_skill"]).strip()
            alias = str(row["alias"]).strip()
            lookup.setdefault(canonical, [canonical])
            if alias not in lookup[canonical]:
                lookup[canonical].append(alias)
    return lookup


def extract_resume_skills(resume_text, skills_df, alias_df):
    clean_text = normalize_text(resume_text)
    alias_lookup = build_alias_lookup(skills_df, alias_df)

    detected_skills = []
    match_details = []

    for canonical_skill, aliases in alias_lookup.items():
        found_alias = None
        for alias in aliases:
            alias_clean = normalize_text(alias)
            pattern = r"\b" + re.escape(alias_clean) + r"\b"
            if re.search(pattern, clean_text):
                found_alias = alias
                break
        if found_alias:
            detected_skills.append(canonical_skill)
            match_details.append({
                "skill": canonical_skill,
                "matched_by": found_alias,
            })

    return sorted(set(detected_skills)), match_details