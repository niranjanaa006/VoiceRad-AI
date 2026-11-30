
from medical_vocabulary import find_possible_corrections

sample = """
Cardio media stinal silhouette is normal.
No plural effusion or pneumo thorax.
"""

results = find_possible_corrections(sample)

print("VoiceRad AI - Medical Terminology Test")
print("--------------------------------------")

for item in results:
    print(
        item["recognised_text"],
        "->",
        item["suggested_term"],
        "|",
        item["status"]
    )
