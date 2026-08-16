import sqlite3

conn = sqlite3.connect("school.db")

cursor = conn.cursor()

print("Connected successfully")


cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
)
""")
cursor.execute("""
INSERT INTO students(name, age, course)
VALUES (?, ?, ?)
""", ("Gabril", 11, "Python"))

# print("Inserted")

students = [
    ("Alice", 20, "Java"),
    ("Bob", 22, "Python"),
    ("Mike", 19, "C++"),
]

cursor.executemany("""
INSERT INTO students(name, age, course)
VALUES (?, ?, ?)
""", students)

# 
cursor.execute("SELECT * FROM students")

rows = cursor.fetchall()

for row in rows:
 print(row)