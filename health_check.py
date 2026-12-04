import psutil
import shutil
from datetime import datetime

DISK_WARN_PERCENT = 90
MEM_WARN_PERCENT = 80
CPU_WARN_PERCENT = 80


def check_disk(path="C:\\"):
    usage = shutil.disk_usage(path)
    return usage.used / usage.total * 100


def check_memory():
    return psutil.virtual_memory().percent


def check_cpu():
    return psutil.cpu_percent(interval=1)


def status(value, limit):
    return "WARN" if value >= limit else "OK"


def main():
    disk = check_disk()
    mem = check_memory()
    cpu = check_cpu()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        f"[{now}]",
        f"Disk: {disk:.1f}% used - {status(disk, DISK_WARN_PERCENT)}",
        f"Memory: {mem:.1f}% used - {status(mem, MEM_WARN_PERCENT)}",
        f"CPU: {cpu:.1f}% used - {status(cpu, CPU_WARN_PERCENT)}",
    ]

    report = "\n".join(lines)
    print(report)

    with open("health_log.txt", "a") as f:
        f.write(report + "\n\n")


if __name__ == "__main__":
    main()