import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ===========================
# Load Dataset
# ===========================
df = pd.read_csv("students_dataset.csv")

# ===========================
# Encode Department
# ===========================
dept_encoder = LabelEncoder()
df["Department"] = dept_encoder.fit_transform(df["Department"])

# ===========================
# Encode Target
# ===========================
risk_encoder = LabelEncoder()
df["Risk_Level"] = risk_encoder.fit_transform(df["Risk_Level"])

# ===========================
# Features
# ===========================
X = df[
    [
        "Department",
        "Attendance",
        "Assignment",
        "Test",
        "Exam",
        "Study_Hours"
    ]
]

# ===========================
# Target
# ===========================
y = df["Risk_Level"]

# ===========================
# Split Data
# ===========================
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# ===========================
# Train Model
# ===========================
model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

# ===========================
# Evaluate
# ===========================
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:", round(accuracy * 100, 2), "%\n")

print(classification_report(y_test, predictions))

# ===========================
# Save Files
# ===========================
joblib.dump(model, "model.pkl")
joblib.dump(dept_encoder, "department_encoder.pkl")
joblib.dump(risk_encoder, "risk_encoder.pkl")

print("\nModel Saved Successfully.")