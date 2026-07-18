from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Student(db.Model):
    __tablename__ = "students"

    id = db.Column(db.Integer, primary_key=True)

    matric_no = db.Column(db.String(20), unique=True, nullable=False)
    fullname = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(100), nullable=False)

    level = db.Column(db.String(10), nullable=False)

    attendance = db.Column(db.Float, nullable=False)
    assignment = db.Column(db.Float, nullable=False)
    test = db.Column(db.Float, nullable=False)

    jamb = db.Column(db.Integer, nullable=False)
    waec = db.Column(db.Float, nullable=False)

    predicted_class = db.Column(db.String(50))

    def __repr__(self):
        return f"<Student {self.fullname}>"