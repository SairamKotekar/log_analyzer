import os
import random
import time
from datetime import datetime

ips = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12",
    "192.168.1.13"
]

paths = [
    "/home",
    "/login",
    "/dashboard",
    "/admin"
]

errors = {
    200: "OK",
    404: "Not Found",
    500: "Internal Server Error"
}

def generate_logs():
    with open("raw_logs.txt", "a") as file:
        for _ in range(100):
            timestamp = datetime.now()
            ip = random.choice(ips)
            path = random.choice(paths)
            status = random.choice([200,200,200,404,500])
            message = errors[status]
            log = (
                f"{timestamp} "
                f"{ip} "
                f"GET "
                f"{path} "
                f"{status} "
                f"{message}\n"
            )
            file.write(log)
            print(log.strip())
            time.sleep(0.1)
if __name__=="__main__":
    generate_logs()
