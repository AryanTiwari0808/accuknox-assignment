import requests
import sqlite3

# --- get the data ---
url = "https://openlibrary.org/search.json?q=python&limit=5"
response = requests.get(url, timeout=10)
data = response.json()
books = data["docs"]

# --- open the database ---
conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        year INTEGER,
        UNIQUE(title, author)
    )
""")

# --- go through each book and save it ---
for book in books:
    title = book.get("title")

    authors = book.get("author_name")
    if authors:
        author = ", ".join(authors)
    else:
        author = "Unknown"

    year = book.get("first_publish_year")
    print(f"{title} | {author} | {year}")

    cursor.execute(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year)
    )

# --- save and close ---
conn.commit()
conn.close()