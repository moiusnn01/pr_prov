from db.db_con import get_connection


def student():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS student
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        fio TEXT NOT NULL,
        age INTEGER NOT NULL,
        phone TEXT NOT NULL,
        height INTEGER NOT NULL)
        """)
    con.commit()


def predmet():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS predmet
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL)
        """)
    con.commit()


def ball():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS ball
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        result TEXT,
        id_predmet INTEGER NOT NULL,
        id_user INTEGER NOT NULL,
        FOREIGN KEY (id_user) REFERENCES student (id) ON DELETE CASCADE,
        FOREIGN KEY (id_predmet) REFERENCES predmet (id) ON DELETE CASCADE
        )
        """)
    con.commit()


def login_psw():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS login_psw
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT NOT NULL UNIQUE,
        psw TEXT,
        role TEXT,
        id_user INTEGER NOT NULL,
        FOREIGN KEY (id_user) REFERENCES student (id) ON DELETE CASCADE
        )
        """)
    con.commit()


def data_types():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS data_types
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE)
        """)
    con.commit()


def methods():
    con = get_connection()
    with con:
        c = con.cursor()
        c.execute("""
        CREATE TABLE IF NOT EXISTS methods
        (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        info TEXT NOT NULL,
        id_type INTEGER NOT NULL,
        FOREIGN KEY (id_type) REFERENCES data_types (id) ON DELETE CASCADE
        )
        """)
    con.commit()


if __name__ == "__main__":
    student()
    predmet()
    ball()
    login_psw()
    data_types()
    methods()