import pandas as pd
import random

departments = [
    "Computer Science",
    "Mathematics",
    "Physics",
    "Chemistry",
    "Biology",
    "Statistics",
    "Information Technology"
]

records = []

for i in range(1, 1001):

    attendance = random.randint(40, 100)
    assignment = random.randint(35, 100)
    test = random.randint(30, 100)
    exam = random.randint(30, 100)
    study_hours = random.randint(1, 20)

    department = random.choice(departments)

    # Academic score
    score = (
        attendance * 0.20 +
        assignment * 0.20 +
        test * 0.20 +
        exam * 0.30 +
        study_hours * 1.5
    )

    # Add realistic variation
    score += random.randint(-15, 15)

    if score >= 80:
        risk = "Low Risk"

    elif score >= 60:
        risk = "Moderate Risk"

    else:
        risk = "High Risk"

    records.append([
        f"COMP/24/{i:04d}",
        department,
        attendance,
        assignment,
        test,
        exam,
        study_hours,
        risk
    ])

df = pd.DataFrame(records, columns=[
    "Matric_No",
    "Department",
    "Attendance",
    "Assignment",
    "Test",
    "Exam",
    "Study_Hours",
    "Risk_Level"
])

df.to_csv("students_dataset.csv", index=False)

print(df.head())
print("\nDataset created successfully.")