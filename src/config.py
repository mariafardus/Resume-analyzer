from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DATASET_DIR = BASE_DIR / "dataset"
EXTERNAL_DATA_DIR = DATASET_DIR / "external"
OUTPUTS_DIR = BASE_DIR / "outputs"

SKILLS_PATH = EXTERNAL_DATA_DIR / "skills.csv"
ROLE_SKILL_MAP_PATH = EXTERNAL_DATA_DIR / "role_skill_map.csv"
SKILL_ALIASES_PATH = EXTERNAL_DATA_DIR / "skill_aliases.csv"
SKILL_METADATA_PATH = EXTERNAL_DATA_DIR / "skill_metadata.csv"

SUPPORTED_FILE_TYPES = ["pdf", "docx"]
DEFAULT_ROLE = "Data Scientist"
FALLBACK_SKILLS = ["Python", "SQL", "Communication"]

STRONG_MATCH_THRESHOLD = 75
MODERATE_MATCH_THRESHOLD = 45

SCORING_WEIGHTS = {
    "coverage_score": 0.50,
    "overlap_ratio_score": 0.25,
    "similarity_score": 0.15,
    "completeness_score": 0.10,
}