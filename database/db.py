import sqlite3
from datetime import datetime
import os

DB_FILE = os.path.join(os.path.dirname(__file__), "sysmon.db")


def create_table():
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS system_stats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            cpu REAL,
            memory REAL,
            disk REAL,
            upload REAL,
            download REAL
        )
    ''')
    conn.commit()
    conn.close()


def insert_stats(cpu, memory, disk, upload, download):
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    c.execute('''
        INSERT INTO system_stats (timestamp, cpu, memory, disk, upload, download)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (timestamp, cpu, memory, disk, upload, download))
    conn.commit()
    conn.close()
