import pyotp

from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash
)

from models.user import User
from models.audit import Audit
from database.database import get_db_connection

from utils.email_service import send_otp
from utils.totp import generate_secret, generate_qr

auth = Blueprint("auth", __name__)


# ===========================================================
# LOGIN
# ===========================================================
@auth.route("/", methods=["GET", "POST"])
@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"].strip()
        password = request.form["password"]

        user = User.login(email, password)

        # -------------------------
        # Email Not Verified
        # -------------------------
        if user == "VERIFY":

            otp = User.save_otp(email)

            send_otp(email, otp)

            flash(
                "Please verify your email first.",
                "warning"
            )

            return redirect(
                url_for(
                    "auth.verify_email",
                    email=email
                )
            )

        # -------------------------
        # Wrong Credentials
        # -------------------------
        if not user:

            flash(
                "Invalid Email or Password",
                "danger"
            )

            return render_template("login.html")

        # -------------------------
        # Save Temporary Session
        # -------------------------
        session["pending_user"] = user["id"]
        session["pending_name"] = user["name"]
        session["pending_email"] = user["email"]
        session["pending_role"] = user["role"]

        # -------------------------
        # First Login
        # -------------------------
        if user["mfa_enabled"] == 0:

            return redirect(
                url_for("auth.setup_mfa")
            )

        # -------------------------
        # Existing User
        # -------------------------
        return redirect(
            url_for("auth.verify_totp")
        )

    return render_template("login.html")


# ===========================================================
# REGISTER
# ===========================================================
@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"].strip()

        email = request.form["email"].strip()

        password = request.form["password"]

        role = request.form["role"]

        conn = get_db_connection()

        existing = conn.execute(
            """
            SELECT *
            FROM users
            WHERE email=?
            """,
            (email,)
        ).fetchone()

        conn.close()

        if existing:

            flash(
                "Email already exists.",
                "warning"
            )

            return redirect(
                url_for("auth.register")
            )

        User.register(
            name,
            email,
            password,
            role
        )

        otp = User.save_otp(email)

        send_otp(email, otp)

        flash(
            "Registration Successful. Please verify your email.",
            "success"
        )

        return redirect(
            url_for(
                "auth.verify_email",
                email=email
            )
        )

    return render_template("register.html")

# ===========================================================
# VERIFY EMAIL
# ===========================================================
@auth.route("/verify/<email>", methods=["GET", "POST"])
def verify_email(email):

    if request.method == "POST":

        otp = request.form["otp"]

        if User.verify_otp(email, otp):

            flash(
                "Email Verified Successfully. Please Login.",
                "success"
            )

            return redirect(
                url_for("auth.login")
            )

        flash(
            "Invalid or Expired OTP",
            "danger"
        )

    return render_template(
        "verify_otp.html",
        email=email
    )


# ===========================================================
# FIRST TIME GOOGLE AUTHENTICATOR SETUP
# ===========================================================
@auth.route("/setup-mfa", methods=["GET", "POST"])
def setup_mfa():

    if "pending_email" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    email = session["pending_email"]

    secret = User.get_mfa_secret(email)

    # Generate Secret Once
    if not secret:

        secret = generate_secret()

        User.save_mfa_secret(
            email,
            secret
        )

    # Generate QR Code
    generate_qr(
        email,
        secret
    )

    # Verify First TOTP
    if request.method == "POST":

        code = request.form["totp"]

        totp = pyotp.TOTP(secret)

        if totp.verify(code):

            User.enable_mfa(email)

            session["user_id"] = session.pop("pending_user")
            session["name"] = session.pop("pending_name")
            session["email"] = session.pop("pending_email")
            session["role"] = session.pop("pending_role")

            Audit.log(
                session["name"],
                session["role"],
                "Google Authenticator Enabled",
                request.remote_addr
            )

            flash(
                "Google Authenticator Configured Successfully.",
                "success"
            )

            if session["role"] == "Admin":
                return redirect(
                    url_for("dashboard.admin_dashboard")
                )

            elif session["role"] == "Faculty":
                return redirect(
                    url_for("dashboard.faculty_dashboard")
                )

            else:
                return redirect(
                    url_for("dashboard.student_dashboard")
                )

        flash(
            "Invalid Authentication Code.",
            "danger"
        )

    return render_template(
        "setup_mfa.html",
        qr_image=f"{email}.png"
    )

# ===========================================================
# VERIFY TOTP (Every Login After First Setup)
# ===========================================================
@auth.route("/verify-totp", methods=["GET", "POST"])
def verify_totp():

    if "pending_email" not in session:

        flash(
            "Please login first.",
            "warning"
        )

        return redirect(
            url_for("auth.login")
        )

    email = session["pending_email"]

    secret = User.get_mfa_secret(email)

    if request.method == "POST":

        code = request.form["totp"]

        totp = pyotp.TOTP(secret)

        if totp.verify(code):

            # Create Login Session
            session["user_id"] = session.pop("pending_user")
            session["name"] = session.pop("pending_name")
            session["email"] = session.pop("pending_email")
            session["role"] = session.pop("pending_role")

            Audit.log(
                session["name"],
                session["role"],
                "User Logged In",
                request.remote_addr
            )

            flash(
                "Login Successful",
                "success"
            )

            if session["role"] == "Admin":

                return redirect(
                    url_for("dashboard.admin_dashboard")
                )

            elif session["role"] == "Faculty":

                return redirect(
                    url_for("dashboard.faculty_dashboard")
                )

            else:

                return redirect(
                    url_for("dashboard.student_dashboard")
                )

        flash(
            "Invalid Authentication Code",
            "danger"
        )

    return render_template("verify_totp.html")


# ===========================================================
# LOGOUT
# ===========================================================
@auth.route("/logout")
def logout():

    if "user_id" in session:

        Audit.log(
            session["name"],
            session["role"],
            "User Logged Out",
            request.remote_addr
        )

    session.clear()

    flash(
        "Logged Out Successfully",
        "success"
    )

    return redirect(
        url_for("auth.login")
    )