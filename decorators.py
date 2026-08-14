from functools import wraps
from flask import session, redirect, url_for


def role_required(*roles):

    def decorator(f):

        @wraps(f)

        def wrapper(*args, **kwargs):

            if "role" not in session:

                return redirect(url_for("auth.login"))

            if session["role"] not in roles:

                return "Unauthorized", 403

            return f(*args, **kwargs)

        return wrapper

    return decorator