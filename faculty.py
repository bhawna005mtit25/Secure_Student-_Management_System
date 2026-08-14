from database.database import get_db_connection


class Faculty:

    @staticmethod
    def add(faculty_id, name, department, designation, email, phone):

        conn = get_db_connection()

        conn.execute("""
        INSERT INTO faculty
        (faculty_id,name,department,designation,email,phone)

        VALUES(?,?,?,?,?,?)
        """,(
            faculty_id,
            name,
            department,
            designation,
            email,
            phone
        ))

        conn.commit()

        conn.close()


    @staticmethod
    def get_all():

        conn=get_db_connection()

        faculty=conn.execute("""

        SELECT *

        FROM faculty

        ORDER BY id DESC

        """).fetchall()

        conn.close()

        return faculty


    @staticmethod
    def get_by_id(id):

        conn=get_db_connection()

        faculty=conn.execute(

            "SELECT * FROM faculty WHERE id=?",

            (id,)

        ).fetchone()

        conn.close()

        return faculty


    @staticmethod
    def update(id,faculty_id,name,department,designation,email,phone):

        conn=get_db_connection()

        conn.execute("""

        UPDATE faculty

        SET faculty_id=?,
            name=?,
            department=?,
            designation=?,
            email=?,
            phone=?

        WHERE id=?

        """,(

            faculty_id,

            name,

            department,

            designation,

            email,

            phone,

            id

        ))

        conn.commit()

        conn.close()


    @staticmethod
    def delete(id):

        conn=get_db_connection()

        conn.execute(

            "DELETE FROM faculty WHERE id=?",

            (id,)

        )

        conn.commit()

        conn.close()