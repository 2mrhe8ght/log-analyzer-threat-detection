import re


def parse_log(file_path):
    """
    Parse authentication log file and return a list of log entries.
    """

    logs = []

    pattern = re.compile(
        r'^(?P<month>\w+)\s+'
        r'(?P<day>\d+)\s+'
        r'(?P<time>\d+:\d+:\d+)\s+'
        r'(?P<host>\S+)\s+'
        r'(?P<service>[\w\-\[\]:]+)\s*'
        r'(?P<message>.*)$'
    )

    with open(file_path, "r", encoding="utf-8", errors="ignore") as file:

        for line in file:

            match = pattern.match(line.strip())

            if match:

                logs.append(match.groupdict())

    return logs