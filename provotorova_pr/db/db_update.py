import sqlite3
try:
    from .db_con import get_connection
except ImportError:
    from db_con import get_connection


def update_method(new_info, name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                UPDATE methods SET info = ?
                WHERE name = ?
                """,
                (new_info, name),
            )
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_method", error)


def update_user_info(column, info, fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                f"UPDATE student SET {column} = ? WHERE fio = ?",
                (info, fio),
            )
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite update_user_info", error)