# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 5
# Question: 5.2

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path(__file__).resolve().parent
students = [
    ("Aarav",78,82,74,80,76),("Diya",91,88,95,90,92),("Kabir",65,70,68,72,66),
    ("Meera",84,79,86,88,82),("Rohan",55,60,58,62,57),("Anaya",96,94,92,98,95),
    ("Vivaan",72,75,70,68,74),("Ira",88,91,85,89,90),("Aditya",43,50,48,52,46),
    ("Sara",80,83,78,85,82),("Arjun",67,64,70,69,66),("Tara",93,90,94,92,96),
    ("Dev",58,62,55,60,59),("Maya",76,80,78,74,79),("Neil",85,87,82,88,84),
    ("Kiara",49,55,52,50,54),("Ishaan",90,86,89,92,88),("Nisha",70,73,75,71,72),
    ("Om",62,65,60,64,63),("Pia",98,96,97,95,99)
]
cols = ["Name","Python","Maths","English","Computer","Science"]
df = pd.DataFrame(students, columns=cols)
subjects = cols[1:]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100
def grade(p):
    if p >= 90: return "A"
    if p >= 80: return "B"
    if p >= 70: return "C"
    if p >= 60: return "D"
    return "F"
df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(folder / "student_marks.csv", index=False)

averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9,5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f")
ax.set_title("Average Marks by Subject")
ax.set_ylabel("Average marks")
ax.grid(axis="y", alpha=.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "subject_averages.png", dpi=300)
plt.close(fig)

grade_counts = df["Grade"].value_counts().sort_index()
fig, ax = plt.subplots(figsize=(7,6))
explode = [0.1 if grade_name == grade_counts.idxmax() else 0 for grade_name in grade_counts.index]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(title="Grade")
fig.tight_layout()
fig.savefig(folder / "grade_distribution.png", dpi=300)
plt.close(fig)

fig, ax = plt.subplots(figsize=(8,5))
ax.hist(df["Percentage"], bins=8, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of students")
ax.grid(axis="y", alpha=.3)
ax.legend()
fig.tight_layout()
fig.savefig(folder / "percentage_histogram.png", dpi=300)
plt.close(fig)

print("Subject averages:")
print(averages)
print("\\nGrade distribution:")
print(grade_counts)
print("\\nStudent results:")
print(df[["Name","Total","Percentage","Grade"]].to_string(index=False))
print("Saved subject_averages.png, grade_distribution.png and percentage_histogram.png")
