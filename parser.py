from database import insert_log
import re

# Regular Expression Pattern
pattern = re.compile(
    r'(\d+-\d+-\d+ \d+:\d+:\d+\.\d+) '
    r'([\d\.]+) '
    r'(\w+) '
    r'(\S+) '
    r'(\d+) '
    r'(.+)'
)

# Open log file
with open("raw_logs.txt", "r") as file:

    # Read each line
    for line in file:

        match = pattern.match(line)

        if match:

            data = {
                "timestamp": match.group(1),
                "ip": match.group(2),
                "method": match.group(3),
                "path": match.group(4),
                "status": int(match.group(5)),
                "message": match.group(6)
            }

            # Print only errors
            if data["status"] != 200:
                print(data)

                insert_log(
                    data["timestamp"],
                    data["ip"],
                    data["method"],
                    data["path"],
                    data["status"],
                    data["message"]
                )