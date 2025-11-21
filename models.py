"""models.py - simple CRUD functions using mysql-connector.

This module intentionally uses simple Python structures (lists, dicts).
"""
from db import get_connection
from mysql.connector import Error


# ==============================
#   INITIALIZE DATABASE
# ==============================
def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # Students table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INT AUTO_INCREMENT PRIMARY KEY,
            roll_no VARCHAR(50) UNIQUE NOT NULL,
            name VARCHAR(255) NOT NULL,
            dob DATE NULL,
            class VARCHAR(50) NULL,
            address TEXT NULL
        )
    """)

    # Attendance table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id INT AUTO_INCREMENT PRIMARY KEY,
            student_id INT NOT NULL,
            date DATE NOT NULL,
            status ENUM('Present','Absent','Late') NOT NULL DEFAULT 'Present',
            remarks VARCHAR(255),
            UNIQUE KEY ua_student_date (student_id, date),
            FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
        )
    """)

    # Subjects table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INT AUTO_INCREMENT PRIMARY KEY,
            subject_name VARCHAR(100) NOT NULL UNIQUE
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()


# ==============================
#   STUDENT CRUD
# ==============================
def add_student(roll_no, name, dob=None, class_name=None, address=None):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """INSERT INTO students (roll_no, name, dob, class, address)
             VALUES (%s, %s, %s, %s, %s)"""
    try:
        cursor.execute(sql, (roll_no, name, dob, class_name, address))
        conn.commit()
        return cursor.lastrowid
    except Error:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()


def get_all_students():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students ORDER BY roll_no")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows or []


def get_student_by_id(student_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM students WHERE id=%s", (student_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    return row


def update_student(student_id, roll_no, name, dob, class_name, address):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """UPDATE students 
             SET roll_no=%s, name=%s, dob=%s, class=%s, address=%s
             WHERE id=%s"""
    cursor.execute(sql, (roll_no, name, dob, class_name, address, student_id))
    conn.commit()
    cursor.close()
    conn.close()


def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (student_id,))
    conn.commit()
    cursor.close()
    conn.close()


# ==============================
#   ATTENDANCE
# ==============================
def mark_attendance(student_id, on_date, status='Present', remarks=None):
    conn = get_connection()
    cursor = conn.cursor()
    sql = """INSERT INTO attendance (student_id, date, status, remarks)
             VALUES (%s, %s, %s, %s)
             ON DUPLICATE KEY UPDATE status=%s, remarks=%s"""
    cursor.execute(sql, (student_id, on_date, status, remarks, status, remarks))
    conn.commit()
    cursor.close()
    conn.close()


def get_attendance_by_date(on_date):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    sql = """SELECT a.*, s.roll_no, s.name 
             FROM attendance a 
             JOIN students s ON s.id=a.student_id
             WHERE a.date=%s
             ORDER BY s.roll_no"""
    cursor.execute(sql, (on_date,))
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows or []


def get_attendance_for_student(student_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
        "SELECT date, status, remarks FROM attendance WHERE student_id=%s ORDER BY date DESC",
        (student_id,),
    )
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows or []


# ==============================
#   SUBJECTS CRUD
# ==============================
def add_subject(name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO subjects (subject_name) VALUES (%s)", (name,))
    conn.commit()
    cursor.close()
    conn.close()


def get_all_subjects():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM subjects ORDER BY subject_name")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows or []


def update_subject(subject_id, name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE subjects SET subject_name=%s WHERE id=%s",
        (name, subject_id),
    )
    conn.commit()
    cursor.close()
    conn.close()


def delete_subject(subject_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM subjects WHERE id=%s", (subject_id,))
    conn.commit()
    cursor.close()
    conn.close()




