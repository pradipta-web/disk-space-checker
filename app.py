import psutil
import time
import os
from datetime import datetime


DISK_WARNING_LIMIT = 80


def format_bytes(size):
    units = ["B", "KB", "MB", "GB", "TB"]

    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"

        size /= 1024

    return f"{size:.2f} PB"


def get_disk_info():
    partitions = psutil.disk_partitions(all=False)
    disk_data = []

    for partition in partitions:
        try:
            usage = psutil.disk_usage(partition.mountpoint)

            disk_data.append({
                "device": partition.device,
                "mountpoint": partition.mountpoint,
                "total": usage.total,
                "used": usage.used,
                "free": usage.free,
                "percent": usage.percent
            })

        except (PermissionError, OSError):
            continue

    return disk_data


def display_disk_info():
    disks = get_disk_info()

    os.system("cls" if os.name == "nt" else "clear")

    print("=" * 65)
    print("                PYTHON DISK SPACE CHECKER")
    print("=" * 65)

    if not disks:
        print("\nNo accessible disk partitions found.")
        return

    for disk in disks:
        print(f"\nDISK: {disk['device']}")
        print("-" * 65)

        print(f"Mount Point : {disk['mountpoint']}")
        print(f"Total Space : {format_bytes(disk['total'])}")
        print(f"Used Space  : {format_bytes(disk['used'])}")
        print(f"Free Space  : {format_bytes(disk['free'])}")
        print(f"Usage       : {disk['percent']}%")

        bar_length = 30
        filled = int(bar_length * disk["percent"] / 100)

        progress_bar = "#" * filled + "-" * (bar_length - filled)

        print(f"\n[{progress_bar}] {disk['percent']}%")

        print("\nDISK STATUS")
        print("-" * 65)

        if disk["percent"] >= DISK_WARNING_LIMIT:
            print("WARNING: Disk space usage is high!")
        else:
            print("Disk space usage is normal.")

    print("\nMONITORING INFORMATION")
    print("-" * 65)

    print(f"Last Updated : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("Refresh Rate : 3 seconds")

    print("\n" + "=" * 65)
    print("Press CTRL+C to stop monitoring.")


def monitor_disk():
    try:
        while True:
            display_disk_info()
            time.sleep(3)

    except KeyboardInterrupt:
        print("\n\nDisk monitoring stopped.")


if __name__ == "__main__":
    monitor_disk()