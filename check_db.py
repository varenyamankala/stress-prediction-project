import sqlite3
import os

db_path = 'db.sqlite3'
print("Checking database at:", db_path)
if os.path.exists(db_path):
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("Tables found:", tables)
    for table in tables:
        name = table[0]
        cursor.execute(f"PRAGMA table_info({name});")
        print(f"Columns in {name}:", cursor.fetchall())
    conn.close()
else:
    print("Database file does not exist!")
