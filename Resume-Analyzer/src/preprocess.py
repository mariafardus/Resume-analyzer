import re

REPLACEMENTS = {
    "powerbi": "power bi",
    "machinelearning": "machine learning",
    "deeplearning": "deep learning",
    "dataanalysis": "data analysis",
    "restapi": "rest api",
    "objectoriented": "object oriented",
    " uiux ": " ui ux ",
    " hr ": " human resources ",
    " pr ": " public relations ",
    " ml ": " machine learning ",
    " dl ": " deep learning ",
    " ai ": " artificial intelligence ",
    " oop ": " object oriented programming ",
}


def normalize_text(text: str) -> str:
    text = " " + text.lower() + " "
    text = re.sub(r"[^a-z0-9\s\+\#\.]", " ", text)
    for old, new in REPLACEMENTS.items():
        text = text.replace(old, new)
    text = re.sub(r"\s+", " ", text)
    return text.strip()