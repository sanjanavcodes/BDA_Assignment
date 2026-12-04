import re
import hashlib
import csv

logs = [
    '192.168.1.10 - - [01/Nov/2026] "GET /home HTTP/1.1" 200 "Mozilla"',
    '192.168.1.11 - - [01/Nov/2026] "POST /login HTTP/1.1" 200 "Mozilla"',
    '192.168.1.12 - - [01/Nov/2026] "GET /account HTTP/1.1" 404 "Mozilla"',
    '192.168.1.13 - - [01/Nov/2026] "GET /transfer HTTP/1.1" 200 "Googlebot"',
    '192.168.1.14 - - [01/Nov/2026] "GET /balance HTTP/1.1" 500 "Mozilla"'
]

pattern = r'(\S+).*?"(\w+) (\S+) HTTP.*?" (\d{3}) "([^"]+)"'

clean = []

for line in logs:
    m = re.search(pattern, line)

    if not m:
        continue

    ip, method, url, status, agent = m.groups()
    status = int(status)

    if 200 <= status < 400 and "bot" not in agent.lower():
        clean.append([
            hashlib.sha256(ip.encode()).hexdigest(),
            method,
            url,
            status
        ])

with open("clickstream_clean.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ip_hash", "method", "url", "status"])
    w.writerows(clean)

print("Input log records:", len(logs))
print("Clean records:", len(clean))

for r in clean:
    print(r[1], r[2], r[3])
