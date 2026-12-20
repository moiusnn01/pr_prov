import sqlite3
from db.db_con import get_connection
from src.evaluations import dict_group
from src.method_type import data_types


def user_insert(fio, age, phone, height):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO student (fio, age, phone, height) VALUES (?, ?, ?, ?)""",
                (fio, age, phone, height),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def login_insert(login, psw, role, fio):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """
                INSERT INTO login_psw (
                login, psw, role, id_user) VALUES (?, ?, ?,
                (select id from student where fio = ?)
                )
                """,
                (login, psw, role, fio),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def predmet_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO predmet (name) VALUES (?)""",
                (name,),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def ball_insert(result, name_predmet, name_user):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO ball (result, id_predmet, id_user) VALUES (
                ?,
                (select id from predmet where name = ?),
                (select id from student where fio = ?)
                )""",
                (result, name_predmet, name_user),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def type_python_insert(name):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO data_types (name) VALUES (?)""",
                (name,),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


def method_type_insert(name, info, name_type):
    try:
        con = get_connection()
        with con:
            c = con.cursor()
            c.execute(
                """INSERT INTO methods (name, info, id_type) VALUES (
                ?, ?,
                (select id from data_types where name = ?))""",
                (name, info, name_type),
            )
            con.commit()
    except sqlite3.Error as error:
        print("Ошибка при работе с SQLite", error)


if __name__ == "__main__":
    for name, value in dict_group.items():
        d = {name: []}
        for i in value.values():
            if type(i) != dict:
                d[name].append(i)
        user_insert([i for i in d][0], d[name][0], d[name][1], d[name][2])

    for name, value in dict_group.items():
        psw = value["телефон"]
        login_insert(name, psw, "user", name)

    predmets = {}
    for name, value in dict_group.items():
        predmet_data = value["оценки"]
        for i in predmet_data:
            predmets.setdefault(i, [])
    for k in predmets:
        predmet_insert(k)

    predmets = {}
    for name, value in dict_group.items():
        predmet_data = value["оценки"]
        for k, v in predmet_data.items():
            for i in v:
                ball_insert(i, k, name)

    for k in data_types.keys():
        type_python_insert(k)

    for name, value in data_types.items():
        for name_method, info_method in value.items():
            method_type_insert(name_method, info_method, name)