import sqlite3
import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

conn = sqlite3.connect("database/logs.db")

query1 = """
SELECT level, COUNT(*) as total
FROM logs
GROUP BY level
"""

query2 = """
SELECT message, COUNT(*) as total
FROM logs
GROUP BY message
ORDER BY total DESC
LIMIT 5
"""

df = pd.read_sql_query(query1, conn)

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



message_df = pd.read_sql_query(query2, conn)
print(message_df)

message_df.plot(
    kind='bar',
    x='message',
    y='total'
)

plt.title("Top 5 Most Frequent Log Messages")
plt.tight_layout()
plt.savefig("charts/top_messages.png")
plt.close()

print("Chart saved to charts/log_levels.png")
print("Chart saved to charts/top_messages.png")
conn.close()