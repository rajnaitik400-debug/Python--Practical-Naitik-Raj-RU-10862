# Name: Naitik Raj
# ERP / Roll Number: RU-25-10862
# Unit: 4
# Question: 4.2

import csv, json
import xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict

folder = Path(__file__).resolve().parent
csv_path = folder / "students.csv"
json_path = folder / "students.json"
xml_path = folder / "students.xml"
html_path = folder / "students.html"

records = [
    [101, "Asha", "CSE", 88, "Pass"], [102, "Ravi", "ECE", 72, "Pass"],
    [103, "Neha", "CSE", 95, "Pass"], [104, "Aman", "ME", 61, "Pass"],
    [105, "Sara", "ECE", 45, "Review"], [106, "Karan", "CSE", 81, "Pass"],
    [107, "Isha", "ME", 77, "Pass"], [108, "Dev", "ECE", 56, "Review"],
    [109, "Maya", "CSE", 69, "Pass"], [110, "Arjun", "ME", 92, "Pass"],
    [111, "Tara", "ECE", 84, "Pass"], [112, "Kabir", "CSE", 38, "Review"]
]
fields = ["ID", "Name", "Branch", "Score", "Status"]
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(fields)
    writer.writerows(records)

with open(csv_path, newline="", encoding="utf-8") as f:
    data = list(csv.DictReader(f))
for row in data:
    row["ID"], row["Score"] = int(row["ID"]), int(row["Score"])
cleaned = [r for r in data if r["Score"] >= 60]
scores = [r["Score"] for r in data]
groups = defaultdict(list)
for r in data:
    groups[r["Branch"]].append(r["Score"])
summary = {
    "total_records": len(data), "mean_score": round(sum(scores)/len(scores), 2),
    "minimum_score": min(scores), "maximum_score": max(scores),
    "branch_count": {k: len(v) for k, v in groups.items()},
    "filtered_records_score_at_least_60": cleaned
}
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write(xml_path, encoding="utf-8", xml_declaration=True)

html_rows = "".join("<tr>" + "".join(f"<td>{r[k]}</td>" for k in fields) + "</tr>" for r in cleaned)
html = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{{font-family:Arial;margin:30px}}table{{border-collapse:collapse;width:100%}}
th,td{{border:1px solid #999;padding:8px;text-align:left}}th{{background:#dce8f5}}</style>
</head><body><h2>Filtered Student Report (Score ≥ 60)</h2>
<p>Mean score: {summary['mean_score']} | Min: {summary['minimum_score']} | Max: {summary['maximum_score']}</p>
<table><tr>{''.join(f'<th>{k}</th>' for k in fields)}</tr>{html_rows}</table></body></html>"""
html_path.write_text(html, encoding="utf-8")
print("Summary:", json.dumps({k:v for k,v in summary.items() if k != "filtered_records_score_at_least_60"}, indent=2))
print("Created students.csv, students.json, students.xml and students.html")
