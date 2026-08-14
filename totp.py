import pyotp
import qrcode
import os


def generate_secret():
    return pyotp.random_base32()


def generate_qr(email, secret):

    totp = pyotp.TOTP(secret)

    uri = totp.provisioning_uri(
        name=email,
        issuer_name="Secure Student Management System"
    )

    img = qrcode.make(uri)

    folder = "static/qrcodes"

    os.makedirs(folder, exist_ok=True)

    path = os.path.join(
        folder,
        f"{email}.png"
    )

    img.save(path)

    return path