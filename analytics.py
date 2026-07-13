import sqlite3
import pandas as pd

conn = sqlite3.connect("logs.db")

df = pd.read_sql(
    "SELECT * FROM error_logs",
    conn
)

print("\nDATABASE DATA\n")
print(df)

print("\nTOP FAILURE IPS\n")
print(
    df["ip"]
    .value_counts()
    .head(5)
)

print("\nERROR COUNTS\n")
print(
    df["status"]
    .value_counts()
)

df["hour"] = pd.to_datetime(
    df["timestamp"]
).dt.hour

print("\nPEAK ERROR HOURS\n")
print(
    df["hour"]
    .value_counts()
)

print("\nTOP FAILURE PATHS\n")
print(
    df["path"]
    .value_counts()
)

df.to_csv(
    "error_report.csv",
    index=False
)

print("\nCSV Report Created")

conn.close()

from notifier import send_alert

error_500 = len(df[df["status"] == 500])

print("\nTOTAL 500 ERRORS")
print(error_500)

if error_500 > 10:
    send_alert(error_500)