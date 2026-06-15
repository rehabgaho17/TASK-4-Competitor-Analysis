import pandas as pd
import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

df = pd.read_csv("data/competitors.csv")

# -------------------------
# FEATURE SCORE (better insight)
# -------------------------
def score(row):
    score = 0
    if row["Certificates"] == "Yes":
        score += 1
    if row["Internships"] == "Yes":
        score += 1
    if "+" in str(row["Courses"]):
        score += 1
    return score

df["FeatureScore"] = df.apply(score, axis=1)

plt.figure()
plt.bar(df["Platform"], df["FeatureScore"])
plt.title("Platform Feature Strength Comparison")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("charts/feature_score.png")
plt.close()

print("Better chart generated")