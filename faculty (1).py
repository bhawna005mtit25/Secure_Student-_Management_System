from flask import Blueprint
from flask import render_template
from flask import request
from flask import redirect
from flask import url_for

from models.faculty import Faculty

from utils.decorators import role_required

faculty_bp=Blueprint("faculty",__name__)


@faculty_bp.route("/faculty")
@role_required("Admin")
def faculty():

    return render_template(

        "faculty.html",

        faculty=Faculty.get_all()

    )


@faculty_bp.route("/faculty/add",methods=["POST"])
@role_required("Admin")
def add_faculty():

    Faculty.add(

        request.form["faculty_id"],

        request.form["name"],

        request.form["department"],

        request.form["designation"],

        request.form["email"],

        request.form["phone"]

    )

    return redirect(url_for("faculty.faculty"))


@faculty_bp.route("/faculty/edit/<int:id>",methods=["GET","POST"])
@role_required("Admin")
def edit_faculty(id):

    if request.method=="POST":

        Faculty.update(

            id,

            request.form["faculty_id"],

            request.form["name"],

            request.form["department"],

            request.form["designation"],

            request.form["email"],

            request.form["phone"]

        )

        return redirect(url_for("faculty.faculty"))

    return render_template(

        "edit_faculty.html",

        faculty=Faculty.get_by_id(id)

    )


@faculty_bp.route("/faculty/delete/<int:id>")
@role_required("Admin")
def delete_faculty(id):

    Faculty.delete(id)

    return redirect(url_for("faculty.faculty"))