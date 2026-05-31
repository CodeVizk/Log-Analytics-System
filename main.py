import sqlite3
from parser import parse_log
import time 

conn = sqlite3.connect("database/logs.db")
cursor = conn.cursor()

with open("logs/app.log", "r") as file:

    for line in file:

        parsed = parse_log(line)

        if parsed:

            timestamp, level, message = parsed

            cursor.execute("""
            INSERT INTO logs(timestamp, level, message)
            VALUES (?, ?, ?)
            """, (timestamp, level, message))
    time.sleep(2)        

conn.commit()
conn.close()

print("Logs inserted successfully")