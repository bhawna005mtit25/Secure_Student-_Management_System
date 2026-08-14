from flask import Blueprint, render_template, session, redirect, url_for

from models.audit import Audit
from models.student import Student
from models.user import User
from utils.decorators import role_required

dashboard_bp = Blueprint("dashboard", __name__)


# ==================================================
# ADMIN DASHBOARD
# ==================================================
@dashboard_bp.route("/admin")
@role_required("Admin")
def admin_dashboard():

    # Safety Check
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    # Dashboard Statistics
    try:
        students = Student.get_count()
    except:
        students = 0

    try:
        faculty = User.get_count_by_role("Faculty")
    except:
        faculty = 0

    try:
        admins = User.get_count_by_role("Admin")
    except:
        admins = 0

    logs = Audit.get_logs()

    return render_template(
        "admin_dashboard.html",
        user=session["name"],
        role=session["role"],
        students=students,
        faculty=faculty,
        admins=admins,
        logs=logs
    )


# ==================================================
# FACULTY DASHBOARD
# ==================================================
@dashboard_bp.route("/faculty")
@role_required("Faculty")
def faculty_dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    return render_template(
        "faculty_dashboard.html",
        username=session["name"]
    )


# ==================================================
# STUDENT DASHBOARD
# ==================================================
@dashboard_bp.route("/student")
@role_required("Student")
def student_dashboard():

    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    return render_template(
        "student_dashboard.html",
        username=session["name"]
    )