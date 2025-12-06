import sqlite3

conn = sqlite3.connect("database/sysmon.db")  # Path to your DB file
c = conn.cursor()

# Check tables
c.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(c.fetchall())

# View last 5 entries
c.execute("SELECT * FROM system_stats ORDER BY id DESC LIMIT 5;")
rows = c.fetchall()
for row in rows:
    print(row)

conn.close()
