from flask import Flask, render_template, request, redirect, url_for
from models import db, Student
print(Student)
print(Student.__table__.columns.keys())
app = Flask(__name__)

# ==========================
# Database Configuration
# ==========================
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///academic_v2.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize Database
db.init_app(app)

# Create Tables
with app.app_context():
    db.create_all()


# ==========================
# Login Page
# ==========================
@app.route("/")
def login():
    return render_template("login.html")


# ==========================
# Dashboard
# ==========================
@app.route("/dashboard")
def dashboard():
    total_students = Student.query.count()
    return render_template(
        "dashboard.html",
        total_students=total_students
    )


# ==========================
# Student Registration
# ==========================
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
            jamb=int(request.form["jamb"]),
            waec=float(request.form["waec"]),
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


# ==========================
# Delete Student
# ==========================
@app.route("/delete/<int:id>")
def delete_student(id):

    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    return redirect(url_for("student"))


# ==========================
# Edit Student (Temporary)
# ==========================
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):

    student = Student.query.get_or_404(id)

    return f"Edit Student: {student.fullname}"


# ==========================
# Run Application
# ==========================
if __name__ == "__main__":
    app.run(debug=True)