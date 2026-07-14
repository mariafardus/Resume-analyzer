import json
import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from src.config import DEFAULT_ROLE, SUPPORTED_FILE_TYPES
from src.explainer import build_negative_factors, build_positive_factors, build_skill_details
from src.extractor import extract_resume_skills
from src.matcher import get_required_skills, match_skills
from src.parser import extract_resume_text
from src.preprocess import normalize_text
from src.recommender import (
    build_career_roadmap,
    build_course_recommendations,
    build_project_recommendations,
)
from src.scorer import compute_match_score, get_match_verdict
from src.taxonomy import load_role_skill_map, load_skill_aliases, load_skill_metadata, load_skills

st.set_page_config(page_title="Hybrid Explainable Resume Analyzer", layout="wide")
st.title("Hybrid Explainable Resume Analyzer")
st.caption("Resume Screening, Skill Gap Detection, and Personalized Recommendations")

skills_df = load_skills()
role_skill_df, role_skill_lookup = load_role_skill_map()
alias_df = load_skill_aliases()
metadata_df = load_skill_metadata()
role_options = sorted(role_skill_df["role"].dropna().unique().tolist())

if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""
if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = None
if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = ""

uploaded_file = st.file_uploader(
    "Upload a resume (PDF or DOCX)",
    type=SUPPORTED_FILE_TYPES,
)

target_role = st.selectbox(
    "Target Role",
    role_options,
    index=role_options.index(DEFAULT_ROLE) if DEFAULT_ROLE in role_options else 0,
)

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.error("Please upload a resume before analysis.")
    else:
        with st.spinner("Analyzing resume..."):
            resume_text = extract_resume_text(uploaded_file)
            clean_text = normalize_text(resume_text)
            resume_skills, match_details = extract_resume_skills(clean_text, skills_df, alias_df)
            required_skills, role_found = get_required_skills(target_role, role_skill_lookup)
            overlap_features = match_skills(resume_skills, required_skills)
            score_output = compute_match_score(resume_text, resume_skills, required_skills, overlap_features)
            predicted_score = score_output["predicted_score"]
            match_verdict = get_match_verdict(predicted_score)

            matched_skill_details, missing_skill_details = build_skill_details(
                overlap_features["matched_skills"],
                overlap_features["missing_skills"],
                match_details,
                metadata_df,
            )
            positive_factors = build_positive_factors(overlap_features["matched_skills"])
            negative_factors = build_negative_factors(missing_skill_details)
            career_roadmap = build_career_roadmap(missing_skill_details)
            course_recommendations = build_course_recommendations(missing_skill_details)
            project_recommendations = build_project_recommendations(missing_skill_details)

            st.session_state.resume_text = resume_text
            st.session_state.uploaded_filename = uploaded_file.name
            st.session_state.analysis_result = {
                "predicted_score": predicted_score,
                "match_verdict": match_verdict,
                "role_found": role_found,
                "analysis_method": "Hybrid modular pipeline: parsing + normalization + CSV skill taxonomy + rule-based extraction + overlap scoring",
                "confidence_note": "This tool supports screening and learning guidance; it is not a final hiring decision engine.",
                "matched_skills": overlap_features["matched_skills"],
                "missing_skills": overlap_features["missing_skills"],
                "matched_skill_details": matched_skill_details,
                "missing_skill_details": missing_skill_details,
                "positive_factors": positive_factors,
                "negative_factors": negative_factors,
                "career_roadmap": career_roadmap,
                "course_recommendations": course_recommendations,
                "project_recommendations": project_recommendations,
                "score_breakdown": score_output,
            }

if st.session_state.uploaded_filename:
    st.success(f"Uploaded file: {st.session_state.uploaded_filename}")

if st.session_state.resume_text.strip():
    st.subheader("Extracted Resume Text")
    st.text_area("Resume Content", st.session_state.resume_text, height=220, disabled=True)

if st.session_state.analysis_result:
    result = st.session_state.analysis_result

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Estimated Match Score", f"{result['predicted_score']:.2f}%")
    c2.metric("Matched Skills", len(result["matched_skills"]))
    c3.metric("Missing Skills", len(result["missing_skills"]))
    total_required = len(result["matched_skills"]) + len(result["missing_skills"])
    c4.metric("Skill Coverage", f"{len(result['matched_skills'])}/{total_required}")

    st.caption(f"Analysis Method: {result['analysis_method']}")
    st.caption(f"Note: {result['confidence_note']}")
    st.subheader(f"Verdict: {result['match_verdict']}")

    left_col, right_col = st.columns(2)
    with left_col:
        st.subheader("Matched Skills")
        st.dataframe(pd.DataFrame(result["matched_skill_details"]), use_container_width=True)
    with right_col:
        st.subheader("Missing Skills")
        st.dataframe(pd.DataFrame(result["missing_skill_details"]), use_container_width=True)

    st.subheader("Positive Factors")
    for item in result["positive_factors"]:
        st.write(f"✅ {item}")

    st.subheader("Negative Factors")
    for item in result["negative_factors"]:
        st.write(f"⚠️ {item}")

    st.subheader("Career Roadmap")
    st.dataframe(pd.DataFrame(result["career_roadmap"]), use_container_width=True)

    st.subheader("Course Recommendations")
    st.dataframe(pd.DataFrame(result["course_recommendations"]), use_container_width=True)

    st.subheader("Project Recommendations")
    st.dataframe(pd.DataFrame(result["project_recommendations"]), use_container_width=True)

    st.subheader("Score Breakdown")
    st.dataframe(pd.DataFrame([result["score_breakdown"]]), use_container_width=True)

    st.download_button(
        label="Download Analysis Report (JSON)",
        data=json.dumps(result, indent=2),
        file_name="resume_analysis_report.json",
        mime="application/json",
    )