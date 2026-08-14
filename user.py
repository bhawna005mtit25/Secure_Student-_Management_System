from database.database import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash
import random
from datetime import datetime, timedelta
import pyotp

class User:

    # -------------------------
    # Register User
    # -------------------------
    @staticmethod
    def register(name, email, password, role):

        conn = get_db_connection()

        hashed_password = generate_password_hash(password)

        conn.execute("""
            INSERT INTO users
            (name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            email,
            hashed_password,
            role
        ))

        conn.commit()
        conn.close()

    # -------------------------
    # Login User
    # -------------------------
    @staticmethod
    def login(email, password):

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        ).fetchone()

        conn.close()

        if not user:
            return None

        if not check_password_hash(
            user["password"],
            password
        ):
            return None

        # Email not verified
        if user["email_verified"] == 0:
            return "VERIFY"

        return user

    # -------------------------
    # Get All Users
    # -------------------------
    @staticmethod
    def get_all():

        conn = get_db_connection()

        users = conn.execute("""
            SELECT id, name, email, role
            FROM users
            ORDER BY id DESC
        """).fetchall()

        conn.close()

        return users

    # -------------------------
    # Get User By ID
    # -------------------------
    @staticmethod
    def get_by_id(user_id):

        conn = get_db_connection()

        user = conn.execute(
            "SELECT * FROM users WHERE id=?",
            (user_id,)
        ).fetchone()

        conn.close()

        return user

    # -------------------------
    # Update User Role
    # -------------------------
    @staticmethod
    def update_role(user_id, role):

        conn = get_db_connection()

        conn.execute(
            "UPDATE users SET role=? WHERE id=?",
            (role, user_id)
        )

        conn.commit()
        conn.close()

    # -------------------------
    # Delete User
    # -------------------------
    @staticmethod
    def delete(user_id):

        conn = get_db_connection()

        conn.execute(
            "DELETE FROM users WHERE id=?",
            (user_id,)
        )

        conn.commit()
        conn.close()

    # -------------------------
    # Save OTP
    # -------------------------
    @staticmethod
    def save_otp(email):

        otp = str(random.randint(100000, 999999))

        expiry = (
            datetime.now() +
            timedelta(minutes=10)
        )

        conn = get_db_connection()

        conn.execute("""
            UPDATE users
            SET
                otp=?,
                otp_expiry=?
            WHERE email=?
        """, (
            otp,
            expiry.strftime("%Y-%m-%d %H:%M:%S"),
            email
        ))

        conn.commit()
        conn.close()

        return otp

    # -------------------------
    # Verify OTP
    # -------------------------
    @staticmethod
    def verify_otp(email, otp):

        conn = get_db_connection()

        user = conn.execute("""
            SELECT *
            FROM users
            WHERE email=?
        """, (email,)).fetchone()

        if not user:
            conn.close()
            return False

        if user["otp"] != otp:
            conn.close()
            return False

        expiry = datetime.strptime(
            user["otp_expiry"],
            "%Y-%m-%d %H:%M:%S"
        )

        if datetime.now() > expiry:
            conn.close()
            return False

        conn.execute("""
            UPDATE users
            SET
                email_verified=1,
                otp=NULL,
                otp_expiry=NULL
            WHERE email=?
        """, (email,))

        conn.commit()
        conn.close()

        return True
    
    # -------------------------
    # Save MFA Secret
    # -------------------------
    @staticmethod
    def save_mfa_secret(email, secret):

        conn = get_db_connection()

        conn.execute("""
            UPDATE users
            SET mfa_secret=?
            WHERE email=?
        """, (
            secret,
            email
        ))

        conn.commit()
        conn.close()
    # -------------------------
    # Get MFA Secret
    # -------------------------
    @staticmethod
    def get_mfa_secret(email):

        conn = get_db_connection()

        user = conn.execute("""
            SELECT mfa_secret
            FROM users
            WHERE email=?
        """, (email,)).fetchone()

        conn.close()

        if user:
            return user["mfa_secret"]

        return None
    # -------------------------
    # Enable MFA
    # -------------------------
    @staticmethod
    def enable_mfa(email):

        conn = get_db_connection()

        conn.execute("""
            UPDATE users
            SET mfa_enabled = 1
            WHERE email = ?
        """, (email,))

        conn.commit()
        conn.close()

    # -------------------------
    # Count Users By Role
    # -------------------------
    @staticmethod
    def get_count_by_role(role):

        conn = get_db_connection()

        count = conn.execute("""
            SELECT COUNT(*)
            FROM users
            WHERE role=?
        """, (role,)).fetchone()[0]

        conn.close()

        return count