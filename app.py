from flask import Flask, render_template, request, redirect, url_for
from models import db, Student
import joblib
import numpy as np

app = Flask(__name__)

# ==========================================
# Machine Learning Model
# ==========================================
model = joblib.load("model.pkl")
department_encoder = joblib.load("department_encoder.pkl")
risk_encoder = joblib.load("risk_encoder.pkl")

# ==========================================
# Database Configuration
# ==========================================
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///academic_v2.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()

# ==========================================
# Login Page
# ==========================================
@app.route("/")
def login():
    return render_template("login.html")


# ==========================================
# Dashboard
# ==========================================
# ==========================================
# Dashboard
# ==========================================
@app.route("/dashboard")
def dashboard():
    total_students = Student.query.count()

    predictions = Student.query.filter(
        Student.predicted_class != "Not Predicted"
    ).count()

    low_risk = Student.query.filter(
        Student.predicted_class == "Low Risk"
    ).count()

    moderate_risk = Student.query.filter(
        Student.predicted_class == "Moderate Risk"
    ).count()

    high_risk = Student.query.filter(
        Student.predicted_class == "High Risk"
    ).count()

    recent_predictions = Student.query.filter(
        Student.predicted_class != "Not Predicted"
    ).order_by(Student.id.desc()).limit(5).all()

    return render_template(
        "dashboard.html",
        total_students=total_students,
        predictions=predictions,
        low_risk=low_risk,
        moderate_risk=moderate_risk,
        high_risk=high_risk,
        recent_predictions=recent_predictions
    )
# ==========================================
# Student Registration
# ==========================================
@app.route("/student", methods=["GET", "POST"])
def student():

    if request.method == "POST":

        new_student = Student(
            fullname=request.form["fullname"],
            matric_no=request.form["matric_no"],
            department=request.form["department"],
            level=request.form["level"],
            attendance=float(request.form["attendance"]),
            assignment=float(request.form["assignment"]),
            test=float(request.form["test"]),
            exam=float(request.form["exam"]),
            study_hours=float(request.form["study_hours"]),
            predicted_class="Not Predicted"
        )

        db.session.add(new_student)
        db.session.commit()

        return redirect(url_for("student"))

    students = Student.query.all()

    return render_template(
        "student.html",
        students=students
    )


# ==========================================
# Predict Student
# ==========================================
# ==========================================
# Predict Student
# ==========================================
@app.route("/predict/<int:id>")
def predict_student(id):

    student = Student.query.get_or_404(id)

    # Encode Department
    try:
        department = department_encoder.transform(
            [student.department]
        )[0]

    except ValueError:
        return (
            f"Department '{student.department}' "
            f"was not found in the trained model."
        )

    # Prepare Features
    features = np.array([[
        department,
        student.attendance,
        student.assignment,
        student.test,
        student.exam,
        student.study_hours
    ]])

    # Predict Risk Level
    prediction = model.predict(features)
    predicted_risk = risk_encoder.inverse_transform(prediction)[0]

    # Prediction Confidence
    probability = model.predict_proba(features)
    confidence = round(np.max(probability) * 100, 2)

    # Recommendation
    if predicted_risk == "Low Risk":

        recommendation = (
            "Maintain your current attendance, "
            "continue studying consistently, "
            "and keep submitting assignments on time."
        )

    elif predicted_risk == "Moderate Risk":

        recommendation = (
            "Increase your weekly study hours, "
            "improve attendance, and seek help "
            "in difficult courses."
        )

    else:

        recommendation = (
            "Immediate academic intervention is recommended. "
            "Meet your academic adviser, increase study time, "
            "and attend tutorials regularly."
        )

    # Save Prediction
    student.predicted_class = predicted_risk
    student.confidence = confidence
    student.recommendation = recommendation

    db.session.commit()

    return redirect(url_for("student"))
# ==========================================
# Prediction Records
# ==========================================
@app.route("/prediction-records")
def prediction_records():

    students = Student.query.filter(
        Student.predicted_class != "Not Predicted"
    ).all()

    return render_template(
        "prediction_records.html",
        students=students
    )
# ==========================================
# Student Report
# ==========================================
@app.route("/report/<int:id>")
def report(id):

    student = Student.query.get_or_404(id)

    return render_template(
        "report.html",
        student=student
    )

# ==========================================
# Edit Student
# ==========================================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    student = Student.query.get_or_404(id)

    return f"Edit Student: {student.fullname}"


# ==========================================
# Delete Student
# ==========================================
@app.route("/delete/<int:id>")
def delete_student(id):

    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    return redirect(url_for("student"))


# ==========================================
# Run Application
# ==========================================
if __name__ == "__main__":
    app.run(debug=True)