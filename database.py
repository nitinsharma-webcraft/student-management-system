import sqlite3

DB_NAME = "students.db"


def get_connection():
  """Database se connection banane ke liye helper function."""
  return sqlite3.connect(DB_NAME)


def connect_db():
  """Students table create karta hai agar pehle se exist na kare."""
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            roll_no INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            course TEXT NOT NULL,
            semester INTEGER NOT NULL,
            phone TEXT NOT NULL
        )
    """)
  conn.commit()
  conn.close()


def add_student(roll_no, name, course, semester, phone):
  """Naya student record add karta hai."""
  try:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
            INSERT INTO students (roll_no, name, course, semester, phone)
            VALUES (?, ?, ?, ?, ?)
        """,
        (roll_no, name, course, semester, phone),
    )
    conn.commit()
    conn.close()
    return True
  except sqlite3.IntegrityError:
    # Agar same roll_no pehle se database mein ho
    return False


def view_students():
  """Saare students ka data return karta hai."""
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("SELECT * FROM students ORDER BY roll_no ASC")
  rows = cursor.fetchall()
  conn.close()
  return rows


def search_student(roll_no):
  """Roll number ke base par ek student search karta hai."""
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
  row = cursor.fetchone()
  conn.close()
  return row


def update_student(roll_no, name, course, semester, phone):
  """Existing student ki details update karta hai."""
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute(
      """
        UPDATE students
        SET name = ?, course = ?, semester = ?, phone = ?
        WHERE roll_no = ?
    """,
      (name, course, semester, phone, roll_no),
  )
  updated = cursor.rowcount
  conn.commit()
  conn.close()
  return updated > 0


def delete_student(roll_no):
  """Roll number ke base par student record delete karta hai."""
  conn = get_connection()
  cursor = conn.cursor()
  cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
  deleted = cursor.rowcount
  conn.commit()
  conn.close()
  return deleted > 0