import sqlite3

# Connect to database
conn = sqlite3.connect("logs.db")

# Create cursor
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS error_logs(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    timestamp TEXT,
    ip TEXT,
    method TEXT,
    path TEXT,
    status INTEGER,
    message TEXT
)
""")

cursor.execute("""
CREATE INDEX IF NOT EXISTS
idx_timestamp
ON error_logs(timestamp)
""")

# Save changes
conn.commit()

print("Database created successfully!")

# Close database
conn.close()


def insert_log(timestamp,
               ip,
               method,
               path,
               status,
               message):

    conn = sqlite3.connect("logs.db")

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO error_logs
        (timestamp,ip,method,path,status,message)
        VALUES(?,?,?,?,?,?)
    """,
    (
        timestamp,
        ip,
        method,
        path,
        status,
        message
    ))

    conn.commit()

    conn.close()