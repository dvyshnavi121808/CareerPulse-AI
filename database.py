import sqlite3

def create_table():
    conn = sqlite3.connect("careerpulse.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            education TEXT,
            college TEXT,
            skills TEXT,
            experience TEXT
        )
    """)

    conn.commit()
    conn.close()


def add_student(name, email, education, college, skills, experience):
    conn = sqlite3.connect("careerpulse.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, email, education, college, skills, experience)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, email, education, college, skills, experience))

    conn.commit()
    conn.close()


def get_students():
    conn = sqlite3.connect("careerpulse.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return students


create_table()