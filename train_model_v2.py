import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# ==========================================
# Sample Training Data
# ==========================================

data = {
    "department": [
        "Computer Science", "Computer Science", "Mathematics", "Mathematics",
        "Physics", "Physics", "Statistics", "Information Technology",
        "Computer Science", "Mathematics"
    ],

    "attendance": [92, 75, 88, 60, 95, 58, 82, 90, 70, 65],

    "gpa": [4.20, 2.30, 3.80, 1.90, 4.50, 2.10, 3.40, 4.10, 2.60, 2.20],

    "cgpa": [4.00, 2.50, 3.70, 2.10, 4.40, 2.00, 3.30, 4.00, 2.70, 2.30],

    "study_hours": [22, 8, 18, 6, 25, 5, 15, 20, 10, 7],

    "risk": [
        "Low Risk", "High Risk", "Low Risk", "High Risk",
        "Low Risk", "High Risk", "Moderate Risk", "Low Risk",
        "Moderate Risk", "Moderate Risk"
    ]
}

df = pd.DataFrame(data)

# ==========================================
# Encode Department
# ==========================================

department_encoder = LabelEncoder()
df["department"] = department_encoder.fit_transform(df["department"])

# ==========================================
# Encode Risk
# ==========================================

risk_encoder = LabelEncoder()
df["risk"] = risk_encoder.fit_transform(df["risk"])

# ==========================================
# Features and Target
# ==========================================

X = df[["department", "attendance", "gpa", "cgpa", "study_hours"]]
y = df["risk"]

# ==========================================
# Train Model
# ==========================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# ==========================================
# Save Model and Encoders
# ==========================================

joblib.dump(model, "model.pkl")
joblib.dump(department_encoder, "department_encoder.pkl")
joblib.dump(risk_encoder, "risk_encoder.pkl")

print("Model retrained successfully!")