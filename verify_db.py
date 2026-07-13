import sqlite3

conn = sqlite3.connect("logs.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM error_logs")

rows = cursor.fetchall()

print("\nDatabase Contents:\n")

for row in rows:
    print(row)
conn.close()