from database.db import get_connection

class Contact:

    @staticmethod
    def save_contact(
        name,
        company,
        email,
        phone,
        service,
        message
    ):

        conn = get_connection()

        cursor = conn.cursor()

        cursor.execute(
        """
        INSERT INTO contacts
        (
        name,
        company,
        email,
        phone,
        service,
        message
        )

        VALUES
        (?,?,?,?,?,?)
        """,

        (
        name,
        company,
        email,
        phone,
        service,
        message
        )
        )

        conn.commit()

        conn.close()