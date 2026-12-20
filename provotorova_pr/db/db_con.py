import sqlite3

def get_connection():
    try:
        con = sqlite3.connect("db/muzaleva.db")
        con.row_factory = sqlite3.Row
        con.execute("PRAGMA foreign_keys = ON")
        print("Успешное подключение!")
        return con
    except Exception:
        print("Ошибка подключения!")

if __name__=='__main__':
    get_connection()
