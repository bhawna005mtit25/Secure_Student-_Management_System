import sqlite3
from config import Config


def get_db_connection():
    conn = sqlite3.connect(Config.DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():

    conn = get_db_connection()
    cursor = conn.cursor()

    # ---------------------------------------
    # Users Table
    # ---------------------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        name TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        password TEXT NOT NULL,

        role TEXT NOT NULL,

        email_verified INTEGER DEFAULT 0,

        otp TEXT,

        otp_expiry TEXT,

        mfa_enabled INTEGER DEFAULT 0,

        mfa_secret TEXT,

        created_at DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # ---------------------------------------
    # Students Table
    # ---------------------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        student_id TEXT UNIQUE NOT NULL,

        name TEXT NOT NULL,

        department TEXT NOT NULL,

        semester INTEGER NOT NULL,

        email TEXT UNIQUE NOT NULL,

        phone TEXT,

        created_at DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # ---------------------------------------
    # Faculty Table
    # ---------------------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS faculty(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        faculty_id TEXT UNIQUE NOT NULL,

        name TEXT NOT NULL,

        department TEXT NOT NULL,

        designation TEXT NOT NULL,

        email TEXT UNIQUE NOT NULL,

        phone TEXT,

        created_at DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    # ---------------------------------------
    # Audit Logs
    # ---------------------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS audit_logs(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        username TEXT NOT NULL,

        role TEXT NOT NULL,

        action TEXT NOT NULL,

        ip_address TEXT,

        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

    )
    """)

    conn.commit()
    conn.close()