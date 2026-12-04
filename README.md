# 🌾 Sankranthi & Pongal Sentiment Analysis Pipeline
### 🤖 Automated Regional Business, Cultural & Agricultural Intelligence | LangChain + Google Gemini

An automated Python-based research and sentiment analysis pipeline powered by **LangChain** and **Google Gemini (`gemini-3.5-flash-lite`)** to explore cultural, commercial, and agricultural sentiment surrounding the upcoming **Sankranthi and Pongal 2027 festivals** across South India.

The project analyzes five states — **Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka** — identifying regional business hubs, festival-related activities, market opportunities, and agricultural trends. The generated insights are consolidated into a structured JSON report for further analysis and validation.

---

## 🎯 Project Objectives

- 🌾 Analyze regional harvesting and agricultural sentiment ahead of Sankranthi and Pongal.
- 🛍️ Understand festival-driven business activities, consumer demand, and commercial opportunities.
- 🎊 Explore cultural traditions, celebrations, and community engagement across South Indian states.
- 📍 Identify important regional business and agricultural hubs.
- 📊 Generate structured research insights through an automated AI-powered workflow.

---

## 🗺️ Regions Covered

| State | Coverage |
|---|---|
| Andhra Pradesh | 4 Business Regions |
| Telangana | 4 Business Regions |
| Tamil Nadu | 4 Business Regions |
| Kerala | 4 Business Regions |
| Karnataka | 4 Business Regions |
| **Total** | **20 Business Regions** |

---

## ⚙️ Features & Workflow

The project uses a structured, multi-stage analytical workflow implemented in Python.

### 1. 📍 Regional Hub Identification
Identifies key commercial, retail, and agricultural regions across the five selected South Indian states.

### 2. 📰 Research & Source Mapping
Maps regional news, business, and agricultural information sources to support the analysis of festival-related developments.

### 3. 🧠 Multi-Dimensional Sentiment Analysis

Evaluates regional insights across three major dimensions:

- **🎊 Cultural Sentiment:** Festival traditions, celebrations, community participation, and regional activities.
- **🛍️ Business Sentiment:** Retail demand, textiles, gold, hospitality, tourism, and consumer spending opportunities.
- **🌱 Agricultural Sentiment:** Harvesting activities, crop trends, paddy, sugarcane, and seasonal agricultural outlook.

### 4. 📑 Structured JSON Generation
Consolidates the generated insights into a structured JSON report, making the output suitable for validation, review, and further analytical processing.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming and automation |
| LangChain | LLM integration and prompt orchestration |
| Google Gemini | AI-powered research and analysis |
| JSON | Structured report generation |
| python-dotenv | Environment variable management |

---

## 🏗️ Engineering Highlights

- **Modular Implementation:** Separates the main analysis workflow from report validation.
- **AI-Powered Prompting:** Uses structured analytical instructions to organize cultural, commercial, and agricultural insights.
- **Secure Credential Management:** Uses environment variables to manage API credentials rather than hardcoding sensitive information.
- **JSON Validation:** Includes a dedicated validation script to inspect the generated report.
- **Error Handling:** Supports handling of API, JSON parsing, and runtime errors.

---

## 📂 Project Structure

```text
sankranthi-sentiment/
│
├── simple_prompt.py
│   └── Main LangChain + Gemini implementation
│
├── check_report.py
│   └── JSON report validation
│
├── sankranthi_analysis.json
│   └── Generated regional sentiment analysis
│
├── requirements.txt
│   └── Python dependencies
│
├── .gitignore
│   └── Excludes sensitive and unnecessary files
│
└── README.md
    └── Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd sankranthi-sentiment
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**macOS / Linux**
```bash
source venv/bin/activate
```

**Windows**
```bash
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Credentials

Create a `.env` file in the project directory:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep your `.env` file private and never upload it to GitHub.

### 5. Run the Analysis

```bash
python simple_prompt.py
```

### 6. Validate the Generated Report

```bash
python check_report.py
```

---

## 📊 Generated Output

**File:** `sankranthi_analysis.json`

The generated JSON report organizes the regional analysis, including:

- State-wise business region coverage.
- Cultural, business, and agricultural insights.
- Regional recommendations and opportunities.
- Consolidated business outlook.
- Data quality indicators and research limitations.

---

## ⚠️ Research Limitations

The generated analysis should be treated as preliminary research until its underlying sources and statistical claims are independently verified.

- Source verification may require additional validation.
- Sentiment scores and statistical measures should not be interpreted as calculated unless supported by verified data.
- Agricultural and business outlooks may change with new regional developments.
- Festival-specific activities can vary across communities and locations.

---

## 👩‍💻 Project Information

**Project:** Sankranthi & Pongal Business Sentiment Analysis Challenge

**Domain:** Business Intelligence | Market Research | AI Automation

**Framework:** LangChain

**LLM:** Google Gemini

**Programming Language:** Python

**Geographical Focus:** Andhra Pradesh, Telangana, Tamil Nadu, Kerala & Karnataka

---

### 🌾 Turning Regional Insights into Business Intelligence

*Exploring how cultural celebrations, consumer behaviour, and agricultural activities shape regional business opportunities during Sankranthi and Pongal.*

