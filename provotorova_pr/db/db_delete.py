import sqlite3
try:
    from .db_con import get_connection
except ImportError:
    from db_con import get_connection


def delete_ball(fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                DELETE FROM ball
                WHERE id_user = (SELECT id FROM student WHERE fio = ?)
                """,
                (fio,),
            )
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)