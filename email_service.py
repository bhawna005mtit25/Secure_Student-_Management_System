from flask_mail import Message
from extensions import mail


def send_otp(email, otp):

    msg = Message(
        subject="Email Verification OTP",
        recipients=[email]
    )

    msg.body = f"""
Welcome to Secure Student Management System

Your OTP is:

{otp}

This OTP is valid for 10 minutes.

Do not share this OTP with anyone.
"""

    mail.send(msg)