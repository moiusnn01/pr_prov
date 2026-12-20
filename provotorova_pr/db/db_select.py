import sqlite3

from db.db_con import get_connection


def users_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
            SELECT * FROM student
            """)
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in users_select_all", error)


def login_psw_select_one(login):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
            SELECT * FROM login_psw WHERE login = ?
            """,
                (login,),
            )
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in login_psw_select_one", error)


def users_select_all_ball(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
            SELECT student.*, predmet.name, ball.result FROM student
            JOIN ball ON student.id = ball.id_user
            JOIN predmet ON ball.id_predmet = predmet.id
            WHERE student.fio = ?
            GROUP BY predmet.id, ball.id
            """,
                (name,),
            )
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in users_select_all_ball", error)


def predmet_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
            SELECT * FROM predmet
            """)
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in predmet_select_all", error)


def type_select_all():
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute("""
            SELECT * FROM data_types
            """)
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in type_select_all", error)


def name_method_select(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
            SELECT * FROM methods WHERE id_type = (select id from data_types where name = ?)
            """,
                (name,),
            )
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in name_method_select", error)


def info_name_method_select(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            res = c.execute(
                """
            SELECT * FROM methods WHERE name = ?
            """,
                (name,),
            )
            res = res.fetchall()
        if not res:
            print("No dates")
            return False
        return res
    except sqlite3.Error as error:
        print("Error with SQLite in info_name_method_select", error)


if __name__ == "__main__":
    pass