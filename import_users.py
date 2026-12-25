import csv
import sqlite3

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
        CREATE  TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT,
            email TEXT UNIQUE
        )
    """)

with open("users.csv", newline ="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"]
        email = row["email"]
        print(name, email)

        cursor.execute(
            "INSERT OR IGNORE INTO users(name, email) values(?, ?)",
            (name, email),     
        )

conn.commit()
conn.close()