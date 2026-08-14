from flask import Blueprint, render_template, redirect, request, url_for

from models.user import User
from utils.decorators import role_required

user_bp = Blueprint("user", __name__)


@user_bp.route("/users")
@role_required("Admin")
def users():

    return render_template(
        "users.html",
        users=User.get_all()
    )


@user_bp.route("/users/edit/<int:id>", methods=["GET", "POST"])
@role_required("Admin")
def edit_user(id):

    if request.method == "POST":

        User.update_role(
            id,
            request.form["role"]
        )

        return redirect(url_for("user.users"))

    return render_template(
        "edit_user.html",
        user=User.get_by_id(id)
    )


@user_bp.route("/users/delete/<int:id>")
@role_required("Admin")
def delete_user(id):

    User.delete(id)

    return redirect(url_for("user.users"))