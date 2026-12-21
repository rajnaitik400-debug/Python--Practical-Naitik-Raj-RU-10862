# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 4
# Question: 4.1

from collections import Counter
from datetime import datetime
from pathlib import Path

folder = Path(__file__).resolve().parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

sample = [
    ("INFO", "Server started successfully"),
    ("INFO", "User login completed"),
    ("WARNING", "Disk space is getting low"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Request processed successfully"),
    ("WARNING", "High memory usage detected"),
    ("INFO", "Backup process started"),
    ("ERROR", "File not found"),
    ("INFO", "User logout completed"),
    ("INFO", "Request processed successfully"),
    ("WARNING", "Response time is high"),
    ("INFO", "Cache refreshed"),
    ("ERROR", "Network connection failed"),
    ("INFO", "Server health check passed"),
    ("INFO", "Backup process completed"),
    ("WARNING", "Disk space is getting low"),
    ("INFO", "New user registered"),
    ("ERROR", "Permission denied"),
    ("INFO", "Request processed successfully"),
    ("INFO", "Server stopped safely")
]
with open(log_file, "w", encoding="utf-8") as f:
    for i, (level, message) in enumerate(sample):
        f.write(f"2026-12-{i+1:02d} 10:00:00 {level} {message}\\n")

with open(log_file, "r", encoding="utf-8") as f:
    lines = f.readlines()
counts = Counter()
words = Counter()
for line in lines:
    parts = line.split()
    if len(parts) >= 3:
        counts[parts[2]] += 1
    words.update(w.strip(".,:!?").lower() for w in parts[3:])

report = [
    "SERVER LOG ANALYSIS REPORT",
    f"Total lines: {len(lines)}",
    f"Total words: {sum(len(line.split()) for line in lines)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    "Severity counts:"
]
report.extend(f"{level}: {counts[level]}" for level in ("INFO", "WARNING", "ERROR"))
report.append("Top 5 frequent words:")
report.extend(f"{word}: {count}" for word, count in words.most_common(5))
with open(report_file, "w", encoding="utf-8") as f:
    f.write("\\n".join(report))
with open(audit_file, "a", encoding="utf-8") as f:
    f.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\\n")
print("\\n".join(report))
print("Created server.log, report.txt and updated audit.txt")
