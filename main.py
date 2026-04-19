import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# -----------------------------
# STEP 1: CREATE POLL DATA
# -----------------------------
np.random.seed(42)

n = 200

data = pd.DataFrame({
    "Timestamp": pd.date_range(start="2024-01-01", periods=n),
    "Age_Group": np.random.choice(["18-24", "25-34", "35-44"], n),
    "Gender": np.random.choice(["Male", "Female"], n),
    "Preferred_Tool": np.random.choice(["Python", "Excel", "R", "Power BI"], n),
    "Satisfaction": np.random.randint(1, 6, n),
    "Feedback": np.random.choice([
        "Great tool", "Very useful", "Needs improvement", "Excellent", "Average experience"
    ], n)
})

# -----------------------------
# STEP 2: CLEANING
# -----------------------------
data = data.drop_duplicates()
data["Timestamp"] = pd.to_datetime(data["Timestamp"])

# -----------------------------
# STEP 3: ANALYSIS
# -----------------------------
tool_counts = data["Preferred_Tool"].value_counts()
satisfaction_avg = data["Satisfaction"].mean()

print("\n📊 Tool Preference Count:")
print(tool_counts)

print("\n⭐ Average Satisfaction:", round(satisfaction_avg, 2))

# -----------------------------
# STEP 4: VISUALIZATION - BAR
# -----------------------------
tool_counts.plot(kind="bar")
plt.title("Preferred Tools")
plt.xlabel("Tool")
plt.ylabel("Votes")
plt.show()

# -----------------------------
# STEP 5: VISUALIZATION - PIE
# -----------------------------
tool_counts.plot(kind="pie", autopct="%1.1f%%")
plt.title("Tool Share")
plt.ylabel("")
plt.show()

# -----------------------------
# STEP 6: LINE CHART (RESPONSES OVER TIME)
# -----------------------------
data["Date"] = data["Timestamp"].dt.date
daily = data.groupby("Date").size()

daily.plot(kind="line")
plt.title("Responses Over Time")
plt.xlabel("Date")
plt.ylabel("Count")
plt.show()

# -----------------------------
# STEP 7: WORD CLOUD (FEEDBACK)
# -----------------------------
text = " ".join(data["Feedback"].astype(str))

wordcloud = WordCloud(width=800, height=400, background_color="white").generate(text)

plt.imshow(wordcloud)
plt.axis("off")
plt.title("Feedback Word Cloud")
plt.show()