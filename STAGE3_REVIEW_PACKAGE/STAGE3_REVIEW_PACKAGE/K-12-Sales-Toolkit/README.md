# 📚 K-8 Sales Intelligence Toolkit
### Built for Literacy Partners | By a Former Teacher + Top 10% SDR + Data Scientist

[![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-Live%20Dashboard-red.svg)](https://streamlit.io)
[![Tests](https://img.shields.io/badge/Tests-12%2F12%20Passing-brightgreen.svg)](#-testing)
[![Gemini AI](https://img.shields.io/badge/AI-Gemini%202.0%20Flash-blueviolet.svg)](https://ai.google.dev/)
[![Literacy Partners](https://img.shields.io/badge/Built%20For-Literacy%20Partners-F7941D.svg)](https://literacypartners.com)
[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/deploy)

---

> *"I didn't just apply for this role. I built the tools I'd use on day one."*

---

## 🚀 Live Demo

| Resource | Link |
|----------|------|
| 📓 Interactive Notebooks | [AetherBlog Portfolio →](https://runforme.app/aetherblog/) |
| 🎯 LA Unified Analysis | [View Flagship Notebook →](01_district_intelligence/la_unified_opportunity_analysis.ipynb) |
| 🖥️ Streamlit Dashboard | [6-Page Intelligence Dashboard →](07_streamlit_demo/) |
| 📄 Territory Report | [One-Click PDF Generator →](src/generate_territory_report.py) |
| 🎬 60-Second Walkthrough | [Watch on Loom →](docs/WALKTHROUGH_SCRIPT.md) |

---

## 👤 Who Built This

I'm a **former K-8 teacher** turned **top-10% SDR** who discovered that the intersection of
education experience and data science creates an unfair sales advantage.

**My Stack:**
- 🍎 5 years K-8 classroom teacher (I speak your buyers' language)
- 📞 Top 10% SDR (134% of quota, built automated prospecting tools)
- 🐍 Python + data science (I build tools that 10x rep efficiency)

**Why this repo exists:**  
Most sales candidates send a resume. I send working tools. Every notebook here solves a
real problem that K-12 education sales teams face every day. This is how I work.

---

## 🗂️ Repo Structure

```
K-12-Sales-Toolkit/
│
├── 📊 01_district_intelligence/        # OPTION A: Account Scoring + Territory Intel
│   ├── la_unified_opportunity_analysis.ipynb       ⭐ THE FLAGSHIP
│   └── california_district_prioritization_model.ipynb
│
├── 🔍 02_competitive_research/          # Market Intelligence + Positioning
│   └── literacy_partners_competitive_positioning.ipynb
│
├── ✉️  03_outreach_automation/           # Personalization at Scale
│   ├── superintendent_research_engine.ipynb        ⭐ AI RESEARCH ENGINE
│   └── personalized_email_generator.py
│
├── 🤝 04_sales_cycle_tools/             # Full Cycle Execution
│   ├── discovery_call_prep_dashboard.ipynb
│   └── hubspot_pipeline_health_analyzer.ipynb
│
├── 📈 05_case_studies/                  # OPTION B + C: Proof of Concept
│   ├── teacher_to_sales_my_journey.ipynb           ⭐ OPTION C: MY STORY
│   ├── solving_teacher_buy_in_challenge.ipynb      ⭐ OPTION B
│   └── k12_sales_is_different_heres_how.ipynb
│
├── 🎯 06_literacy_partners_custom/      # Company-Specific Deep Work
│   └── my_first_90_days_plan.ipynb                 ⭐ BONUS WEAPON
│
├── 🎨 07_streamlit_demo/                # Interactive Live Tools (6 Pages)
│   ├── app.py                                       ⭐ DISTRICT DASHBOARD
│   └── pages/
│       ├── 01_district_prioritizer.py
│       ├── 02_superintendent_intel.py
│       ├── 03_email_generator.py
│       ├── 04_pipeline_tracker.py
│       ├── 05_battle_cards.py
│       └── 06_deal_coach.py                         ⭐ AI SALES COACH
│
├── 🔧 src/                              # Core Modules
│   ├── data_fetchers.py                  # 5 live CA public data pipelines
│   ├── researcher.py                     # AI superintendent research (Gemini)
│   ├── visualization_theme.py            # Branded chart factory
│   └── generate_territory_report.py      # One-click PDF territory reports
│
├── data/processed/                       # Cached live data
├── tests/                                # 12 tests (all passing)
├── requirements.txt
└── README.md                            ← YOU ARE HERE
```

---

## 🏆 The 3 Power Notebooks

### ⭐ Option A: The Nuclear Weapon
**`01_district_intelligence/la_unified_opportunity_analysis.ipynb`**

A complete data-driven analysis of LA Unified — the largest district in California —
identifying a **$2.5M+ opportunity** for Literacy Partners. Built with **live CAASPP data**
(936 real CA districts), ESSER grant intelligence, and CDE administrator contacts.

→ [View on AetherBlog](#) | [Open in Colab](#)

---

### ⭐ Option B: Solving the Real Problem
**`05_case_studies/solving_teacher_buy_in_challenge.ipynb`**

Data-backed analysis of why 68% of district PD pilots fail (teacher resistance),
with a Pilot Readiness Scorecard that helps reps qualify better and close faster.

→ [View on AetherBlog](#) | [Open in Colab](#)

---

### ⭐ Option C: My Story
**`05_case_studies/teacher_to_sales_my_journey.ipynb`**

Honest, data-driven narrative of my transition from K-8 teacher → top-10% SDR,
with the actual tools I built and the metrics they produced.

→ [View on AetherBlog](#) | [Open in Colab](#)

---

## ⚡ Quick Start

```bash
# Clone the repo
git clone https://github.com/nebula-aether-helios/K-12-Sales-Toolkit.git
cd K-12-Sales-Toolkit/K-12-Sales-Toolkit

# Install dependencies
pip install -r requirements.txt

# Set up environment (optional — works without API keys using fallback data)
cp .env.example .env
# Add: GOOGLE_API_KEY=your_gemini_key (free tier)

# Fetch live data from CA public APIs
python data/run_data_collection.py

# Launch the Streamlit dashboard
cd 07_streamlit_demo
streamlit run app.py

# Generate a territory report (PDF)
python src/generate_territory_report.py --metro "Los Angeles"
```

---

## 🔑 Environment Variables

Create a `.env` file (copy from `.env.example`):

```
GOOGLE_API_KEY=your_gemini_key_here
HUBSPOT_API_KEY=your_hubspot_key_here
SERPAPI_KEY=your_key_here
```

> ⚠️ Never commit your `.env` file. It is git-ignored.
> All tools work without API keys — deterministic fallbacks are built in.

---

## 📊 Data Sources (All Free, Public)

| Source | Data | Access |
|--------|------|--------|
| [CAASPP](https://caaspp.cde.ca.gov/) | CA Student ELA Test Scores (936 districts) | Public |
| [CDE FRPM](https://www.cde.ca.gov/) | Enrollment, Demographics, Poverty Rates | Public |
| [CDE Admin Directory](https://www.cde.ca.gov/ds/si/ds/) | Superintendent Names, Email, Phone | Public |
| [USASpending.gov](https://usaspending.gov) | ESSER Federal Education Grants | Public |
| [Ed-Data.org](https://www.eddata.org) | District Profiles + Budget Data | Public |
| [Google Gemini](https://ai.google.dev/) | AI Insight Synthesis (free tier) | API Key |

---

## 🛠️ Tech Stack

| Layer | Tools |
|-------|-------|
| **Data Pipelines** | pandas, numpy, requests, BeautifulSoup |
| **AI / NLP** | google-generativeai (Gemini 2.0 Flash) |
| **Visualization** | Plotly (branded executive theme), matplotlib, seaborn |
| **Web App** | Streamlit (6 pages, custom CSS, brand system) |
| **PDF Reports** | fpdf2 (territory intelligence reports) |
| **Scoring** | scikit-learn (RandomForestClassifier in notebooks), weighted linear formula (Streamlit) |
| **CRM Ready** | hubspot-api-client (pipeline tracker integration) |
| **CLV Modeling** | lifetimes (BG/NBD + Gamma-Gamma district partnership value) |
| **Testing** | pytest, pytest-cov (12/12 tests, CI/CD via GitHub Actions) |

---

## 🏗️ Architecture

```
caaspp-elpac.ets.org ──> fetch_caaspp_data() ──> caaspp_ela_2025.csv ──┐
cde.ca.gov/frpm ───────> fetch_frpm_data() ───> frpm_2025.csv ────────┤
cde.ca.gov/districts ──> fetch_cde_admin_directory() ──────────────────┤
api.usaspending.gov ───> fetch_esser_grants() ──> esser_grants_ca.csv ─┤
ed-data.org ───────────> scrape_la_metro_districts() ──────────────────┘
                                    │
                         ┌──────────┴──────────┐
                         ▼                      ▼
              researcher.py               utils.py
              (Gemini AI briefs)    (data joining + scoring)
                         │                      │
                         ▼                      ▼
              Superintendent Intel     District Prioritizer
              Email Generator          Pipeline Tracker
              AI Deal Coach            Battle Cards
                         │
                         ▼
              generate_territory_report.py ──> Executive PDF
```

---

## 🎨 Brand System

Every visualization, dashboard page, and PDF report uses the **Literacy Partners brand system**:

| Color | Hex | Usage |
|-------|-----|-------|
| Deep Blue | `#2E5A88` | Primary: headers, titles, trust |
| Vibrant Orange | `#F7941D` | Accent: CTAs, highlights, energy |
| Light Blue | `#6B9ACE` | Supporting: secondary data series |
| Soft Orange | `#FDB462` | Supporting: warmth |
| Slate Gray | `#586573` | Neutral: body text, labels |
| Cream | `#FFF5E6` | Background: inviting, warm |

---

## 🧪 Testing

```bash
pytest tests/ -v --tb=short
```

All 12 tests pass without API keys (fallback paths exercised):

| Test Class | Tests | Validates |
|-----------|-------|-----------|
| TestCaasppData | 4 | Live CAASPP data fetcher + CSV output |
| TestEsserGrants | 2 | USASpending ESSER grants API |
| TestEdDataScraper | 2 | Ed-Data.org profile scraping |
| TestResearcher | 3 | Superintendent research + AI brief |
| TestScoringLogic | 1 | Partnership readiness scoring (0-100) |

---

## 📬 Contact

I built this because I believe in Literacy Partners' mission.
Every child deserves joyful, rigorous, equitable literacy instruction —
and every teacher deserves the tools to deliver it.

I'd love to show you how this toolkit would accelerate your pipeline.

📧 **[your.email@gmail.com]**  
💼 **[LinkedIn Profile URL]**  
🌐 **[AetherBlog Portfolio URL]**

---

*Built with 🍎 (for education) + 🐍 (Python) + ❤️ (for Literacy Partners' mission)*
