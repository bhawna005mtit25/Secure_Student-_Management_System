from database.database import get_db_connection


class Student:

    # ---------------------------------
    # Add Student
    # ---------------------------------
    @staticmethod
    def add(student_id, name, department, semester, email):

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO students
        (student_id, name, department, semester, email)
        VALUES (?, ?, ?, ?, ?)
        """, (
            student_id,
            name,
            department,
            semester,
            email
        ))

        conn.commit()
        conn.close()

    # ---------------------------------
    # Get All Students
    # ---------------------------------
    @staticmethod
    def get_all():

        conn = get_db_connection()

        students = conn.execute("""
        SELECT *
        FROM students
        ORDER BY id DESC
        """).fetchall()

        conn.close()

        return students

    # ---------------------------------
    # Get Total Student Count
    # ---------------------------------
    @staticmethod
    def get_count():

        conn = get_db_connection()

        count = conn.execute("""
        SELECT COUNT(*)
        FROM students
        """).fetchone()[0]

        conn.close()

        return count

    # ---------------------------------
    # Delete Student
    # ---------------------------------
    @staticmethod
    def delete(student_id):

        conn = get_db_connection()

        conn.execute(
            "DELETE FROM students WHERE id=?",
            (student_id,)
        )

        conn.commit()
        conn.close()

    # ---------------------------------
    # Get Student By ID
    # ---------------------------------
    @staticmethod
    def get_by_id(student_id):

        conn = get_db_connection()

        student = conn.execute(
            "SELECT * FROM students WHERE id=?",
            (student_id,)
        ).fetchone()

        conn.close()

        return student

    # ---------------------------------
    # Update Student
    # ---------------------------------
    @staticmethod
    def update(student_id, sid, name, department, semester, email):

        conn = get_db_connection()

        conn.execute("""
        UPDATE students
        SET
            student_id=?,
            name=?,
            department=?,
            semester=?,
            email=?
        WHERE id=?
        """, (
            sid,
            name,
            department,
            semester,
            email,
            student_id
        ))

        conn.commit()
        conn.close()