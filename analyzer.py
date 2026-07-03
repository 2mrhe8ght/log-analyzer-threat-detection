import re
from collections import Counter


def analyze_logs(logs):

    successful = 0
    failed = 0

    failed_ips = []

    parsed_logs = []

    for log in logs:

        message = log["message"]

        username = "Unknown"
        ip = "Unknown"

        # Extract Username
        user_match = re.search(r'for (\w+)', message)
        if user_match:
            username = user_match.group(1)

        # Extract IP Address
        ip_match = re.search(r'from ([0-9]+\.[0-9]+\.[0-9]+\.[0-9]+)', message)
        if ip_match:
            ip = ip_match.group(1)

        status = "Unknown"

        if "Accepted password" in message:

            status = "Success"
            successful += 1

        elif "Failed password" in message:

            status = "Failed"
            failed += 1
            failed_ips.append(ip)

        parsed_logs.append({

            "time": f'{log["month"]} {log["day"]} {log["time"]}',
            "username": username,
            "ip": ip,
            "status": status

        })

    # Threat Alerts
    ip_counter = Counter(failed_ips)

    alerts = []
    attack_info = None

    for ip, count in ip_counter.items():

        if count >= 5:

            alerts.append({

                "type": "Possible Brute Force Attack",
                "ip": ip,
                "count": count

            })

            if attack_info is None:

                for log in parsed_logs:

                    if log["ip"] == ip and log["status"] == "Failed":

                        attack_info = {

                            "time": log["time"],
                            "username": log["username"],
                            "ip": ip,
                            "count": count,
                            "severity": "HIGH"

                        }

                        break

    # Timeline Data
    timeline_counter = Counter()

    for log in parsed_logs:

        if log["status"] == "Failed":

            # Example: "Jun 10 08:13"
            minute = log["time"][:12]

            timeline_counter[minute] += 1

    timeline_labels = list(timeline_counter.keys())
    timeline_values = list(timeline_counter.values())

    return {

        "total": len(logs),
        "success": successful,
        "failed": failed,
        "alerts": alerts,
        "logs": parsed_logs,

        "attack_info": attack_info,

        "timeline_labels": timeline_labels,
        "timeline_values": timeline_values

    }