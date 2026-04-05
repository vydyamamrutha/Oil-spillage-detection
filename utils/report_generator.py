import csv
import json
import io

def generate_text_report(detections, filename="report.txt"):
    lines = []
    for i, det in enumerate(detections):
        lines.append(f"Detection {i+1}: {det}")
    report = "\n".join(lines)
    with open(filename, "w") as f:
        f.write(report)
    return report

def generate_csv_report(detections, filename="report.csv"):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["Index", "Detection"])
    for i, det in enumerate(detections):
        writer.writerow([i+1, det])
    return output.getvalue()

def generate_json_report(detections, filename="report.json"):
    data = {"detections": detections, "total": len(detections)}
    return json.dumps(data, indent=2)