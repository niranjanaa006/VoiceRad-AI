
import re

MEDICAL_VOCABULARY = {
    "anatomy": [
        "cardiomediastinal silhouette",
        "cardiac silhouette",
        "hemidiaphragm",
        "costophrenic angle",
        "lung fields",
        "pleural space",
        "bowel loops",
    ],

    "chest_findings": [
        "pneumothorax",
        "pleural effusion",
        "consolidation",
        "atelectasis",
        "air-space opacity",
        "pulmonary edema",
        "cardiomegaly",
        "lung opacity",
    ],

    "abdomen_findings": [
        "bowel gas pattern",
        "dilated bowel loops",
        "free intraperitoneal air",
        "air-fluid levels",
        "bowel obstruction",
        "abdominal calcification",
    ],
}

POSSIBLE_CORRECTIONS = {
    "cardio media stinal": "cardiomediastinal",
    "cardio mediastinal": "cardiomediastinal",
    "plural effusion": "pleural effusion",
    "pleural fusion": "pleural effusion",
    "new mo thorax": "pneumothorax",
    "pneumo thorax": "pneumothorax",
    "air space opacity": "air-space opacity",
    "aspace opacity": "air-space opacity",
    "consolation": "consolidation",
    "cardio megaly": "cardiomegaly",
}


def find_possible_corrections(text):
    suggestions = []

    for incorrect, suggested in POSSIBLE_CORRECTIONS.items():
        pattern = r"\b" + re.escape(incorrect) + r"\b"

        if re.search(pattern, text, re.IGNORECASE):
            suggestions.append({
                "recognised_text": incorrect,
                "suggested_term": suggested,
                "status": "Needs human verification"
            })

    return suggestions


def get_vocabulary():
    return MEDICAL_VOCABULARY
