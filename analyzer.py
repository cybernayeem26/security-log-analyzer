import re
from collections import defaultdict, Counter
import csv
import os

FAILED_PATTERN = r"login failed.*ip=([\d\.]+)"
SUCCESS_PATTERN = r"login success.*ip=([\d\.]+)"

def analyze_logs(file_path):
    failed_ips = []
    success_ips = []

    with open(file_path, "r") as file:
        logs = file.readlines()

    for line in logs:
        failed = re.search(FAILED_PATTERN, line)
        success = re.search(SUCCESS_PATTERN, line)

        if failed:
            failed_ips.append(failed.group(1))

        if success:
            success_ips.append(success.group(1))

    # Count occurrences
    failed_count = Counter(failed_ips)

    # Suspicious IP rule: more than 2 failures
    suspicious_ips = {ip: count for ip, count in failed_count.items() if count >= 2}

    report = {
        "total_logs": len(logs),
        "failed_attempts": len(failed_ips),
        "successful_logins": len(success_ips),
        "suspicious_ips": suspicious_ips
    }

    return report


def export_csv(report, filename="reports/report.csv"):

    os.makedirs("reports", exist_ok=True)

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total Logs", report["total_logs"]])
        writer.writerow(["Failed Attempts", report["failed_attempts"]])
        writer.writerow(["Successful Logins", report["successful_logins"]])

        writer.writerow([])
        writer.writerow(["Suspicious IPs"])

        for ip, count in report["suspicious_ips"].items():
            writer.writerow([ip, count])