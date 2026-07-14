import pandas as pd

from src.config import (
    ROLE_SKILL_MAP_PATH,
    SKILLS_PATH,
    SKILL_ALIASES_PATH,
    SKILL_METADATA_PATH,
)


def load_skills():
    df = pd.read_csv(SKILLS_PATH)
    df.columns = [c.strip().lower() for c in df.columns]
    return df


def load_role_skill_map():
    df = pd.read_csv(ROLE_SKILL_MAP_PATH, header=None, names=["role", "skill"])
    df["role"] = df["role"].astype(str).str.strip()
    df["skill"] = df["skill"].astype(str).str.strip()
    role_map = df.groupby("role")["skill"].apply(list).to_dict()
    return df, role_map


def load_skill_aliases():
    try:
        df = pd.read_csv(SKILL_ALIASES_PATH)
        df.columns = [c.strip().lower() for c in df.columns]
        return df
    except FileNotFoundError:
        return pd.DataFrame(columns=["canonical_skill", "alias"])


def load_skill_metadata():
    try:
        df = pd.read_csv(SKILL_METADATA_PATH)
        df.columns = [c.strip().lower() for c in df.columns]
        return df
    except FileNotFoundError:
        return pd.DataFrame(columns=["skill", "priority", "category", "reason"])