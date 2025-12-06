import argparse
from plyer import notification
from monitor.system_monitor import start_monitoring
from reports.reporter import generate_report

def main():
    parser = argparse.ArgumentParser(description="System Monitoring CLI Tool")

    subparsers = parser.add_subparsers(dest="command")

    # Monitor command
    monitor_cmd = subparsers.add_parser("monitor", help="Start real-time system monitoring")
    monitor_cmd.add_argument("--interval", type=int, default=1, help="Logging interval in seconds")
    monitor_cmd.add_argument("--cpu-threshold", type=float, default=80.0, help="CPU usage alert threshold")
    monitor_cmd.add_argument("--memory-threshold", type=float, default=75.0, help="Memory usage alert threshold")
    monitor_cmd.add_argument("--disk-threshold", type=float, default=90.0, help="Disk usage alert threshold")

    # Report command
    report_cmd = subparsers.add_parser("report", help="Generate report from logged data")
    report_cmd.add_argument("--last", type=int, default=24, help="Last N hours for report")

    args = parser.parse_args()

    if args.command == "monitor":
        start_monitoring(
            interval=args.interval,
            cpu_threshold=args.cpu_threshold,
            memory_threshold=args.memory_threshold,
            disk_threshold=args.disk_threshold
        )
    elif args.command == "report":
        generate_report(last_hours=args.last)
    else:
        parser.print_help()

def send_alert(title, message):
    """
    Sends a desktop notification.
    Works on Windows, macOS, Linux.
    """
    notification.notify(
        title=title,
        message=message,
        timeout=5  # Duration in seconds
    )


if __name__ == "__main__":
    main()
