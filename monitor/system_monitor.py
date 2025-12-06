import psutil
import os
import time
from plyer import notification
from database.db import create_table, insert_stats
from monitor.process_monitor import get_top_cpu_processes, get_top_memory_processes

def send_alert(title, message):
    """
    Sends a desktop notification.
    Works on Windows, macOS, Linux.
    """
    notification.notify(
        title=title,
        message=message,
        timeout=5  # seconds
    )

def get_system_stats():
    stats = {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage('/').percent,
        "net": psutil.net_io_counters()
    }
    return stats

def print_stats(current, previous_net):
    upload = (current["net"].bytes_sent - previous_net.bytes_sent) / 1024
    download = (current["net"].bytes_recv - previous_net.bytes_recv) / 1024

    os.system("cls" if os.name == "nt" else "clear")
    print("=== System Monitor ===")
    print(f"CPU Usage:       {current['cpu']}%")
    print(f"Memory Usage:    {current['memory']}%")
    print(f"Disk Usage:      {current['disk']}%")
    print(f"Upload Speed:    {upload:.2f} KB/s")
    print(f"Download Speed:  {download:.2f} KB/s\n")

    # Top CPU processes
    print("Top CPU Processes:")
    for proc in get_top_cpu_processes():
        print(f"PID:{proc['pid']}  Name:{proc['name'][:15]:15}  CPU:{proc['cpu_percent']:.1f}%")

    # Top Memory processes
    print("\nTop Memory Processes:")
    for proc in get_top_memory_processes():
        print(f"PID:{proc['pid']}  Name:{proc['name'][:15]:15}  Memory:{proc['memory_percent']:.1f}%")

    return upload, download


def start_monitoring(interval=1, log_to_db=True,
                     cpu_threshold=80.0, memory_threshold=75.0, disk_threshold=90.0):
    prev_net = psutil.net_io_counters()

    if log_to_db:
        create_table()

    while True:
        # 1. Get current system stats
        current = get_system_stats()
        upload, download = print_stats(current, prev_net)

        # 2. Log stats to database
        if log_to_db:
            insert_stats(
                cpu=current['cpu'],
                memory=current['memory'],
                disk=current['disk'],
                upload=upload,
                download=download
            )

        # 3. Check thresholds and send alerts (Step 4 goes here)
        if current['cpu'] > cpu_threshold:
            print(f"⚠ ALERT: CPU usage high! ({current['cpu']}%)")
            send_alert("CPU Alert", f"CPU usage high: {current['cpu']}%")

        if current['memory'] > memory_threshold:
            print(f"⚠ ALERT: Memory usage high! ({current['memory']}%)")
            send_alert("Memory Alert", f"Memory usage high: {current['memory']}%")

        if current['disk'] > disk_threshold:
            print(f"⚠ ALERT: Disk usage high! ({current['disk']}%)")
            send_alert("Disk Alert", f"Disk usage high: {current['disk']}%")

        # 4. Update previous network stats
        prev_net = current["net"]

        # 5. Wait for next interval
        time.sleep(interval)