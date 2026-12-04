
import os
import json
import time
from datetime import date
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI


# =====================================================
# 1. CONFIGURATION
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("GOOGLE_API_KEY")

MODEL_NAME = "gemini-3.5-flash-lite"

INPUT_FILE = BASE_DIR / "sankranthi_analysis.json"
OUTPUT_FILE = BASE_DIR / "sankranthi_report.json"

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY is missing in your .env file")


# =====================================================
# 2. RESEARCH SOURCES
# =====================================================

RESEARCH_SOURCES = [
    {
        "source_name": "The Hindu",
        "source_url": "https://www.thehindu.com/",
        "published_date": None,
        "verified_finding": "Information pending verification"
    }
]


# =====================================================
# 3. INITIALIZE GEMINI
# =====================================================

llm = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=API_KEY,
    max_retries=2,
    timeout=120
)


# =====================================================
# 4. LOAD INPUT JSON
# =====================================================

def load_input():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# =====================================================
# 5. CREATE RESEARCH PROMPT
# =====================================================

def create_prompt(input_data):

    return f"""
You are a South Indian regional business and agricultural
market research analyst.

PROJECT:
Sankranthi and Pongal Business Sentiment Challenge.

FESTIVAL YEAR: 2027

REPORT DATE: {date.today().isoformat()}

STATES TO ANALYZE:
1. Andhra Pradesh
2. Telangana
3. Tamil Nadu
4. Kerala
5. Karnataka

RESEARCH OBJECTIVES:

Stage A:
Identify important business and agricultural regions
in all five states.

Stage B:
Identify relevant regional news, financial and
agricultural information sources.

Stage C:
Analyze the following sentiment categories:
- Cultural sentiment
- Business sentiment
- Harvesting sentiment

Stage D:
Consolidate findings and generate a valid JSON report.

BUSINESS ANALYSIS:
Identify business sectors, business opportunities,
regional demand and potential market risks.

AGRICULTURAL ANALYSIS:
Consider paddy, sugarcane, agricultural procurement,
crop production, rainfall and commodity prices.

SOURCE REQUIREMENTS:

Include a top-level "research_sources" array.

Each source must contain:
- source_name
- source_url
- published_date
- verified_finding

Do not invent publication dates, statistics,
news articles, URLs or verified findings.

If information cannot be verified, explicitly
write "Information pending verification".

OUTPUT JSON STRUCTURE:

{{
    "project": "Sankranthi Business Sentiment Challenge",
    "festival": "Sankranthi and Pongal",
    "festival_year": 2027,
    "report_date": "{date.today().isoformat()}",
    "coverage": [],
    "research_methodology": [],
    "states_analysis": [],
    "cross_state_business_opportunities": [],
    "consolidated_summary": {{}},
    "research_sources": [],
    "data_quality": {{}}
}}

IMPORTANT:
- Cover all five states.
- Include the business regions separately.
- Include sentiment details and business risks.
- Include cross-state business opportunities.
- Distinguish verified information from estimates.
- Do not invent statistics or claim live research
  unless supported by actual source evidence.
- Return valid JSON only.
- Do not return Markdown or explanations.

EXISTING PROJECT INPUT:

{json.dumps(input_data, indent=2, ensure_ascii=False)}
"""


# =====================================================
# 6. EXTRACT JSON RESPONSE
# =====================================================

def extract_json(response):

    content = response.content

    if isinstance(content, list):
        content = "".join(
            item.get("text", "")
            for item in content
            if isinstance(item, dict)
        )

    content = content.strip()

    if content.startswith("```"):
        content = content.replace("```json", "", 1)
        content = content.replace("```", "")

    return json.loads(content.strip())


# =====================================================
# 7. GENERATE REPORT WITH RETRIES
# =====================================================

def generate_report(input_data):

    prompt = create_prompt(input_data)

    for attempt in range(3):

        try:

            print("\nStage A: Identifying business regions...")
            print("Stage B: Analyzing festival sentiment...")
            print("Stage C: Consolidating findings...")

            response = llm.invoke(prompt)

            print("Stage D: Validating and saving JSON...")

            report = extract_json(response)

            return report

        except Exception as error:

            print(f"\nAttempt {attempt + 1} failed.")
            print("Error:", str(error))

            if attempt < 2:
                wait_time = 5 * (2 ** attempt)

                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

            else:
                raise


# =====================================================
# 8. VALIDATE REPORT
# =====================================================

def validate_report(report):

    required_fields = [
        "project",
        "festival",
        "festival_year",
        "report_date",
        "coverage",
        "research_methodology",
        "states_analysis",
        "cross_state_business_opportunities",
        "consolidated_summary",
        "research_sources",
        "data_quality"
    ]

    for field in required_fields:

        if field not in report:
            raise ValueError(
                f"Missing required JSON field: {field}"
            )

    expected_states = {
        "Andhra Pradesh",
        "Telangana",
        "Tamil Nadu",
        "Kerala",
        "Karnataka"
    }

    actual_states = {
        item.get("state")
        for item in report["states_analysis"]
    }

    if actual_states != expected_states:
        raise ValueError(
            "State analysis must contain all five states."
        )

    # Add the research source provided in the project.

    report["research_sources"] = RESEARCH_SOURCES

    # Record verification limitations.

    report["data_quality"]["source_verification"] = (
        "Pending independent verification"
    )

    return report


# =====================================================
# 9. SAVE FINAL JSON REPORT
# =====================================================

def save_report(report):

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\nSUCCESS! Report generated.")
    print(f"Output: {OUTPUT_FILE}")

    print("\nFinal JSON Output:\n")

    print(
        json.dumps(
            report,
            indent=4,
            ensure_ascii=False
        )
    )


# =====================================================
# 10. MAIN EXECUTION
# =====================================================

def main():

    try:

        input_data = load_input()

        report = generate_report(input_data)

        report = validate_report(report)

        save_report(report)

    except Exception as error:

        print("\nREPORT GENERATION FAILED")

        print({
            "status": "error",
            "error_type": type(error).__name__,
            "message": str(error)
        })


if __name__ == "__main__":
    main()