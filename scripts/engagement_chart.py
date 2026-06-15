import matplotlib.pyplot as plt
import os

os.makedirs("charts", exist_ok=True)

engagement = {
    "Coursera": 85,
    "Internshala": 75,
    "Udemy": 90
}

platforms = list(engagement.keys())
scores = list(engagement.values())

plt.figure(figsize=(7,4))
plt.bar(platforms, scores)

plt.title("User Engagement Comparison")
plt.xlabel("Platform")
plt.ylabel("Engagement Score")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("charts/engagement_score.png")
plt.close()

print("engagement_score.png created successfully")