import json
import os

REPORTS = [
    "reports/nginx-report.json",
    "reports/trivy-fs-report.json"
]

summary = {}

for report_file in REPORTS:

    if not os.path.exists(report_file):
        continue

    high = 0
    critical = 0

    with open(report_file, "r") as f:
        data = json.load(f)

    for result in data.get("Results", []):
        for vuln in result.get("Vulnerabilities", []):
            severity = vuln.get("Severity")

            if severity == "HIGH":
                high += 1
            elif severity == "CRITICAL":
                critical += 1

    summary[os.path.basename(report_file)] = {
        "HIGH": high,
        "CRITICAL": critical
    }

with open("reports/summary-report.json", "w") as f:
    json.dump(summary, f, indent=4)

print("Report generated successfully.")
