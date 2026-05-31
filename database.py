import sqlite3

conn = sqlite3.connect("database/logs.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    level TEXT,
    message TEXT
)
""")

conn.commit()
conn.close()

print("Database created successfully")