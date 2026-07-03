import csv
from datetime import datetime


def export_csv(logs):

    filename = f"logsentry_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"

    filepath = f"reports/{filename}"

    with open(filepath, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Time",
            "Username",
            "IP Address",
            "Status"
        ])

        for log in logs:

            writer.writerow([
                log["time"],
                log["username"],
                log["ip"],
                log["status"]
            ])

    return filepath, filename