
import json

file_path = "sankranthi_report.json"

with open(file_path, "r", encoding="utf-8") as file:
    report = json.load(file)

print("\n===== SANKRANTHI REPORT VALIDATION =====")

print("Project:", report["project"])

print("Festival year:", report["festival_year"])

print("Total states:", len(report["states_analysis"]))

total_regions = 0

for state in report["states_analysis"]:
    regions = state["business_regions"]

    total_regions += len(regions)

    print(
        state["state"],
        "->",
        len(regions),
        "business regions"
    )

print("\nTotal business regions:", total_regions)

print(
    "\nResearch sources:",
    len(report["research_sources"])
)

print(
    "Overall business outlook:",
    report["consolidated_summary"]["overall_business_outlook"]
)

print("\n===== VALIDATION COMPLETED =====")
