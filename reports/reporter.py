import sqlite3
from datetime import datetime, timedelta
import os

DB_FILE = os.path.join(os.path.dirname(__file__), "../database/sysmon.db")

def fetch_data(last_hours=24):
    """
    Fetch system stats from SQLite for the last `last_hours`.
    """
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    since = datetime.now() - timedelta(hours=last_hours)
    since_str = since.strftime("%Y-%m-%d %H:%M:%S")

    c.execute("""
        SELECT cpu, memory, disk, upload, download
        FROM system_stats
        WHERE timestamp >= ?
    """, (since_str,))
    
    rows = c.fetchall()
    conn.close()
    return rows

def generate_report(last_hours=24):
    data = fetch_data(last_hours)
    if not data:
        print(f"No data available for the last {last_hours} hours.")
        return

    cpu_vals = [row[0] for row in data]
    mem_vals = [row[1] for row in data]
    disk_vals = [row[2] for row in data]
    upload_vals = [row[3] for row in data]
    download_vals = [row[4] for row in data]

    print(f"\n=== System Report: Last {last_hours} Hours ===")
    print(f"Average CPU Usage:       {sum(cpu_vals)/len(cpu_vals):.2f}%")
    print(f"Maximum CPU Usage:       {max(cpu_vals):.2f}%")
    print(f"Average Memory Usage:    {sum(mem_vals)/len(mem_vals):.2f}%")
    print(f"Maximum Memory Usage:    {max(mem_vals):.2f}%")
    print(f"Average Disk Usage:      {sum(disk_vals)/len(disk_vals):.2f}%")
    print(f"Maximum Disk Usage:      {max(disk_vals):.2f}%")
    print(f"Total Upload:            {sum(upload_vals):.2f} KB")
    print(f"Total Download:          {sum(download_vals):.2f} KB\n")
