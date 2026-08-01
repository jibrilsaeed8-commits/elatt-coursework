"""7.5 Database Creation – Creates a Students table and inserts a record."""

import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS Students (
        StudentID INTEGER PRIMARY KEY,
        Name TEXT NOT NULL,
        Course TEXT NOT NULL
    )
""")

cursor.execute("DELETE FROM Students")

cursor.execute("INSERT INTO Students VALUES (101, 'Sam', 'Software Development')")
connection.commit()

cursor.execute("SELECT * FROM Students")
rows = cursor.fetchall()

print("--- Students Table ---")
print(f"{'ID':<10}{'Name':<20}{'Course'}")
print("-" * 45)
for row in rows:
    print(f"{row[0]:<10}{row[1]:<20}{row[2]}")

connection.close()
