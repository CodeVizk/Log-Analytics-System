import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("database/logs.db")

query = """
SELECT level, COUNT(*) as total
FROM logs
GROUP BY level
"""

df = pd.read_sql_query(query, conn)

print(df)

df.plot(
    kind='bar',
    x='level',
    y='total'
)

plt.title("Log Level Distribution")

plt.savefig("charts/log_levels.png")

plt.show()

conn.close()