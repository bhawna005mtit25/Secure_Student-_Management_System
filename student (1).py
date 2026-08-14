from flask import Blueprint, render_template, request, redirect, session, url_for
from models.audit import Audit
from models.student import Student
from utils.decorators import role_required

student_bp = Blueprint("student", __name__)


@student_bp.route("/students")
@role_required("Admin", "Faculty", "Student")
def students():

    data = Student.get_all()

    return render_template(
        "students.html",
        students=data
    )


@student_bp.route("/students/add", methods=["POST"])
@role_required("Admin"," Faculty")
def add_student():

    Student.add(
        request.form["student_id"],
        request.form["name"],
        request.form["department"],
        request.form["semester"],
        request.form["email"]
    )
    
    Audit.log(
        session["name"],
        session["role"],
        f"Added Student {request.form['student_id']}",
        request.remote_addr
    )

    return redirect(url_for("student.students"))


@student_bp.route("/students/delete/<int:id>")
@role_required("Admin")
def delete_student(id):
    Audit.log(
        session["name"],
        session["role"],
        f"Deleted Student {id}",
        request.remote_addr
    )
    Student.delete(id)
    

    return redirect(url_for("student.students"))

@student_bp.route("/students/edit/<int:id>")
@role_required("Admin", "Faculty")
def edit_student(id):

    student = Student.get_by_id(id)

    return render_template(
        "edit_student.html",
        student=student
    )


@student_bp.route("/students/update/<int:id>", methods=["POST"])
@role_required("Admin", "Faculty")
def update_student(id):

    Student.update(
        id,
        request.form["student_id"],
        request.form["name"],
        request.form["department"],
        request.form["semester"],
        request.form["email"]
    )
    Audit.log(
        session["name"],
        session["role"],
        f"Updated Student {id}",
        request.remote_addr
    )
    return redirect(url_for("student.students"))