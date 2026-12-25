import sqlite3

conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("Select id, title, author, year from books")
rows = cursor.fetchall()

for row in rows:
    print(row)

print(len(rows))

conn.close()
