import re
import psycopg2
from datetime import datetime

# LOG_FILE = "/var/log/auth.log"
LOG_FILE = "sample_log.log"

try:
    conn = psycopg2.connect(
        host = "localhost",
        dbname = "logs_db",
        user = "postgres",
        password = "<your-password>"
    )

    print("Connection established!")

    cur = conn.cursor()

    with open(LOG_FILE, 'r') as f:
        for line in f:
            if "Failed password" in line:
                timestamp = line.split()[0:3]
                timestamp = ' '.join(timestamp)

                ip_match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
                ip = ip_match.group(1) if ip_match else "unknown"

                cur.execute(
                    "INSERT INTO log_errors (timestamp, ip_address, error_type, message) VALUES (%s, %s, %s, %s)", 
                    (datetime.now(), ip, "Failed Login", line.strip())
                )

    conn.commit()
    conn.close()
    print("Logs inserted Successfully.")

except Exception as e:
    print(str("Error: ", e))

