# Name: Aishwarya Sharma
# Roll Number: RU-25-10122
# Unit: 4
# Question Number: 4.1

from collections import Counter
from datetime import datetime
import re


def create_sample_log(filename):
    sample_lines = [
        "2026-12-01 09:00:00 INFO Server started successfully",
        "2026-12-01 09:05:12 INFO User login successful",
        "2026-12-01 09:08:31 WARNING Disk space is getting low",
        "2026-12-01 09:10:05 ERROR Database connection failed",
        "2026-12-01 09:12:44 INFO Retry database connection",
        "2026-12-01 09:15:20 INFO Database connection successful",
        "2026-12-01 09:18:02 WARNING High memory usage detected",
        "2026-12-01 09:20:15 INFO Backup process started",
        "2026-12-01 09:22:50 INFO Backup process completed",
        "2026-12-01 09:25:11 ERROR File permission denied",
        "2026-12-01 09:27:30 INFO User logout successful",
        "2026-12-01 09:30:00 INFO Server health check passed",
        "2026-12-01 09:33:17 WARNING Response time is high",
        "2026-12-01 09:35:49 INFO Cache cleared successfully",
        "2026-12-01 09:38:22 ERROR Service unavailable",
        "2026-12-01 09:40:10 INFO Service restarted",
        "2026-12-01 09:42:33 INFO User login successful",
        "2026-12-01 09:45:00 WARNING CPU usage is high",
        "2026-12-01 09:48:19 INFO Scheduled task completed",
        "2026-12-01 09:50:00 INFO Server shutdown initiated"
    ]
    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(sample_lines) + "\n")


def analyze_log(filename):
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    lines = content.splitlines()
    words = re.findall(r"\b[A-Za-z]+\b", content.lower())
    severity_counts = {level: 0 for level in ("INFO", "WARNING", "ERROR")}

    for line in lines:
        for level in severity_counts:
            if f" {level} " in line:
                severity_counts[level] += 1

    report = [
        "SERVER LOG ANALYSIS REPORT",
        "=" * 35,
        f"Total lines: {len(lines)}",
        f"Total words: {len(words)}",
        f"Total characters: {len(content)}",
        "",
        "Severity counts:"
    ]
    for level, count in severity_counts.items():
        report.append(f"{level}: {count}")

    report.extend(["", "Top 5 most frequent words:"])
    for word, count in Counter(words).most_common(5):
        report.append(f"{word}: {count}")

    with open("report.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(report) + "\n")

    with open("audit.txt", "a", encoding="utf-8") as file:
        file.write(f"Analysis executed at: {datetime.now().isoformat(timespec='seconds')}\n")

    print("\n".join(report))
    print("\nSaved report.txt and appended audit.txt.")


def main():
    log_file = "server.log"
    create_sample_log(log_file)
    print("Sample server.log created with 20 entries.")
    analyze_log(log_file)


if __name__ == "__main__":
    main()
