from database.database import get_db_connection


class Audit:

    @staticmethod
    def log(username, role, action, ip):

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO audit_logs
        (username, role, action, ip_address)
        VALUES (?,?,?,?)
        """, (
            username,
            role,
            action,
            ip
        ))

        conn.commit()
        conn.close()

    @staticmethod
    def get_logs():

        conn = get_db_connection()

        logs = conn.execute("""
        SELECT *
        FROM audit_logs
        ORDER BY timestamp DESC
        """).fetchall()

        conn.close()

        return logs