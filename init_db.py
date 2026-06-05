import sqlite3

conn = sqlite3.connect("bookings.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    trek TEXT,
    people INTEGER,
    days INTEGER,
    message TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully!")
