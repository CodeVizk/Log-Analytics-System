import sqlite3
import pandas as pd
import matplotlib

matplotlib.use("Agg")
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
plt.tight_layout()

plt.savefig("charts/log_levels.png")

plt.close()

conn.close()

print("Chart saved to charts/log_levels.png")
