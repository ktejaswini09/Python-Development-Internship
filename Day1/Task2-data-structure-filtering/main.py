import json
import csv

print("DATA STRUCTURE FILTERING")
print("------------------------")

# Read JSON file
with open("data/students.json", "r") as file:
    json_data = json.load(file)

print("\nJSON Data:")
print(json_data)

# Read CSV file
with open("data/students.csv", "r") as file:
    csv_data = list(csv.DictReader(file))

print("\nCSV Data:")
print(csv_data)

# Filter students with marks >= 80

filtered_students = []

for student in json_data["students"]:
    if student["marks"] >= 80:
        filtered_students.append(student)

print("\nFiltered Students:")
for student in filtered_students:
    print(student)

    # Filter students with marks >= 80

filtered_students = []

for student in json_data["students"]:
    if student["marks"] >= 80:
        filtered_students.append(student)

print("\nFiltered Students:")
for student in filtered_students:
    print(student)

    # Filter CSV students with marks >= 80

filtered_csv = []

for student in csv_data:
    if int(student["marks"]) >= 80:
        filtered_csv.append(student)

print("\nFiltered CSV Students:")

for student in filtered_csv:
    print(student)

# Generate Summary Audit Report

total_students = len(json_data["students"])
json_selected = len(filtered_students)
csv_selected = len(filtered_csv)

audit_report = f"""
DATA STRUCTURE FILTERING - SUMMARY AUDIT
=========================================

Total JSON Records: {total_students}
JSON Records Selected: {json_selected}

Total CSV Records: {len(csv_data)}
CSV Records Selected: {csv_selected}

Filtering Condition: Marks >= 80

JSON Selected Students:
"""

for student in filtered_students:
    audit_report += f"{student['name']} - {student['marks']}\n"

audit_report += "\nCSV Selected Students:\n"

for student in filtered_csv:
    audit_report += f"{student['name']} - {student['marks']}\n"

# Save report to output folder
with open("output/summary_audit.txt", "w") as file:
    file.write(audit_report)

print("\nSummary audit generated successfully!")