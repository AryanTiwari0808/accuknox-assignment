# AccuKnox Assignment 1

By Aryan Tiwari

## Setup

```
pip install -r requirements.txt
```

## 1. Books API to SQLite

Files: `books.py`, `show_books.py`

```
python books.py
python show_books.py
```

- API used: Open Library Search API (`https://openlibrary.org/search.json?q=python&limit=5`)
- What it stores: Book `id`, `title`, `author` (defaults to `"Unknown"` if missing), and `year` in the `books` table of `books.db`
- If I run it twice: Duplicates are skipped because of `UNIQUE(title, author)` and `INSERT OR IGNORE`

## 2. Student scores chart

Files: `scores.py`, `scores.json`

First, start the server in one terminal and keep it running:

```
python -m http.server 8000
```

Then open a second terminal and run:

```
python scores.py
```

- Where the data comes from: `scores.json` served locally at `http://localhost:8000/scores.json`
- Average score: `75.3`

![Chart](scores_chart.png)

## 3. CSV to SQLite

Files: `import_users.py`, `users.csv`, `show_users.py`

```
python import_users.py
python show_users.py
```

- Columns in the CSV: `name`, `email`
- Duplicate or empty emails: Duplicate emails are ignored (`email TEXT UNIQUE` with `INSERT OR IGNORE`). Empty emails are not explicitly filtered out — the first one would be inserted as `""`, and subsequent empty ones ignored as duplicates.