"""
utils.py
Shared utilities for the Streamlit dashboard.
Loads and joins real data from processed CSVs when available.
"""
import streamlit as st
import pandas as pd
import numpy as np
import os
import sys
from datetime import datetime

# ---------------------------------------------------------------------------
# Make src/ importable so pages can use the visualization theme
# ---------------------------------------------------------------------------
_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)
_SRC_DIR = os.path.join(_REPO_ROOT, "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

try:
    from visualization_theme import LiteracyPartnersBrand  # noqa: E402
    _BRAND = LiteracyPartnersBrand
except ImportError:
    class _FallbackBrand:
        DEEP_BLUE = "#2E5A88"
        VIBRANT_ORANGE = "#F7941D"
        LIGHT_BLUE = "#6B9ACE"
        SOFT_ORANGE = "#FDB462"
        SLATE_GRAY = "#586573"
        CREAM = "#FFF5E6"
        SUCCESS_GREEN = "#2CA02C"
        WARNING_AMBER = "#FF9800"
        CRITICAL_RED = "#D62728"
        NEUTRAL_GRAY = "#95A5A6"
    _BRAND = _FallbackBrand
    LiteracyPartnersBrand = _FallbackBrand

# ---------------------------------------------------------------------------
# Backward-compatible COLORS dict (maps old keys to brand system)
# ---------------------------------------------------------------------------
COLORS = {
    "primary":   _BRAND.DEEP_BLUE,
    "secondary": _BRAND.LIGHT_BLUE,
    "accent":    _BRAND.VIBRANT_ORANGE,
    "danger":    _BRAND.CRITICAL_RED,
    "light":     _BRAND.CREAM,
    "lp_purple": "#5C4B8A",
    "success":   _BRAND.SUCCESS_GREEN,
    "warning":   _BRAND.WARNING_AMBER,
    "slate":     _BRAND.SLATE_GRAY,
}


# ---------------------------------------------------------------------------
# Full brand CSS
# ---------------------------------------------------------------------------
def load_css():
    """Inject Literacy Partners brand CSS into the Streamlit page."""
    st.markdown(f"""
    <style>
        /* ---- Brand Variables ---- */
        :root {{
            --lp-deep-blue: {LiteracyPartnersBrand.DEEP_BLUE};
            --lp-vibrant-orange: {LiteracyPartnersBrand.VIBRANT_ORANGE};
            --lp-light-blue: {LiteracyPartnersBrand.LIGHT_BLUE};
            --lp-soft-orange: {LiteracyPartnersBrand.SOFT_ORANGE};
            --lp-slate: {LiteracyPartnersBrand.SLATE_GRAY};
            --lp-cream: {LiteracyPartnersBrand.CREAM};
        }}

        /* ---- Typography ---- */
        html, body, [class*="st-"] {{
            font-family: Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
        }}

        /* ---- Headers ---- */
        .main-header {{
            font-size: 2.4rem;
            font-weight: 800;
            color: var(--lp-deep-blue);
            margin-bottom: 0.2rem;
        }}
        .sub-header {{
            font-size: 1.1rem;
            color: var(--lp-vibrant-orange);
            margin-bottom: 1.5rem;
            font-weight: 500;
        }}

        /* ---- Hero Section ---- */
        .hero-section {{
            background: linear-gradient(135deg, var(--lp-deep-blue) 0%, var(--lp-light-blue) 100%);
            padding: 2.5rem 2rem;
            border-radius: 12px;
            color: white;
            margin-bottom: 2rem;
        }}
        .hero-section h1 {{
            color: white;
            margin: 0;
            font-size: 2.5rem;
            font-weight: 800;
        }}
        .hero-section p {{
            color: rgba(255, 255, 255, 0.9);
            margin-top: 0.5rem;
            font-size: 1.1rem;
        }}

        /* ---- Highlight Box ---- */
        .highlight-box {{
            background: linear-gradient(135deg, var(--lp-deep-blue), var(--lp-vibrant-orange));
            color: white;
            border-radius: 12px;
            padding: 1.5rem;
            margin-bottom: 1.5rem;
        }}

        /* ---- Metric Cards ---- */
        .metric-card {{
            background: white;
            border-radius: 12px;
            padding: 1.2rem;
            border-left: 4px solid var(--lp-vibrant-orange);
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        }}
        div[data-testid="stMetric"] {{
            background: var(--lp-cream);
            border-radius: 10px;
            padding: 1rem;
            border-left: 4px solid var(--lp-vibrant-orange);
        }}
        div[data-testid="stMetric"] label {{
            color: var(--lp-slate);
            font-weight: 600;
        }}
        div[data-testid="stMetric"] div[data-testid="stMetricValue"] {{
            color: var(--lp-deep-blue);
            font-weight: 700;
        }}

        /* ---- Tier Badges ---- */
        .tier-1 {{ background-color: #FFEBEB; border-left: 4px solid {LiteracyPartnersBrand.CRITICAL_RED}; padding: 0.75rem; border-radius: 8px; }}
        .tier-2 {{ background-color: #FFF8E1; border-left: 4px solid var(--lp-vibrant-orange); padding: 0.75rem; border-radius: 8px; }}
        .tier-3 {{ background-color: #E8F5E9; border-left: 4px solid var(--lp-deep-blue); padding: 0.75rem; border-radius: 8px; }}

        /* ---- Research / Insight Cards ---- */
        .research-brief {{
            background: white;
            border-left: 4px solid var(--lp-vibrant-orange);
            padding: 1.5rem;
            margin: 1rem 0;
            border-radius: 5px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        .research-brief h3 {{ color: var(--lp-deep-blue); margin-top: 0; }}

        .insight-box {{
            background: var(--lp-cream);
            border-radius: 8px;
            padding: 1rem;
            margin: 0.5rem 0;
        }}
        .insight-box strong {{ color: var(--lp-deep-blue); }}

        /* ---- Buttons ---- */
        .stButton > button {{
            background-color: var(--lp-vibrant-orange);
            color: white;
            border-radius: 8px;
            border: none;
            font-weight: 600;
            padding: 0.6rem 1.5rem;
            transition: all 0.3s ease;
        }}
        .stButton > button:hover {{
            background-color: var(--lp-deep-blue);
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.2);
        }}

        /* ---- Tabs ---- */
        button[data-baseweb="tab"] {{
            font-weight: 600;
        }}

        /* ---- Sidebar ---- */
        section[data-testid="stSidebar"] {{
            background-color: var(--lp-cream);
        }}

        /* ---- At-risk / Healthy status cards ---- */
        .at-risk-alert {{
            background: #FFF3CD;
            border-left: 4px solid {LiteracyPartnersBrand.WARNING_AMBER};
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }}
        .healthy-status {{
            background: #D4EDDA;
            border-left: 4px solid {LiteracyPartnersBrand.SUCCESS_GREEN};
            padding: 1rem;
            border-radius: 5px;
            margin: 1rem 0;
        }}

        /* ---- Dashboard title (pipeline tracker) ---- */
        .dashboard-title {{
            background: linear-gradient(135deg, var(--lp-deep-blue) 0%, var(--lp-vibrant-orange) 100%);
            padding: 2rem;
            border-radius: 10px;
            color: white;
            margin-bottom: 2rem;
        }}
        .dashboard-title h1 {{ color: white; margin: 0; }}

        /* ---- Hide default Streamlit branding ---- */
        #MainMenu {{ visibility: hidden; }}
        footer {{ visibility: hidden; }}

        /* ---- Footer ---- */
        .footer-note {{
            font-size: 0.8rem;
            color: {LiteracyPartnersBrand.NEUTRAL_GRAY};
            text-align: center;
            margin-top: 2rem;
        }}
    </style>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def _find_data_file(filename: str) -> str | None:
    """Search common relative paths for a processed data file."""
    candidates = [
        os.path.join(os.path.dirname(__file__), "..", "data", "processed", filename),
        os.path.join("K-12-Sales-Toolkit", "data", "processed", filename),
        os.path.join("data", "processed", filename),
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    return None


@st.cache_data
def load_district_data() -> pd.DataFrame:
    """
    Load district data from processed CSVs.

    Joins CAASPP proficiency, FRPM enrollment/demographics, and
    Ed-Data district profiles when available. Falls back to
    CAASPP-only with estimated enrichment fields.
    """
    # --- Load CAASPP ELA ---
    caaspp_path = _find_data_file("caaspp_ela_2025.csv") or _find_data_file("caaspp_ela_2024.csv")
    if not caaspp_path:
        return _generate_fallback_data()

    caaspp = pd.read_csv(caaspp_path)
    if "grade" in caaspp.columns:
        caaspp = caaspp.groupby(["district_name", "county_name"], dropna=False).agg({
            "percentage_standard_met_and_above": "mean",
            "students_tested": "sum",
        }).reset_index()
        caaspp.rename(columns={
            "percentage_standard_met_and_above": "pct_ela_proficient",
            "students_tested": "enrollment_k8",
        }, inplace=True)

    df = caaspp.copy()

    # --- Join FRPM (enrollment + poverty) ---
    frpm_path = _find_data_file("frpm_2025.csv") or _find_data_file("frpm_2024.csv")
    if frpm_path:
        frpm = pd.read_csv(frpm_path)
        if "district_name" in frpm.columns:
            frpm_agg = frpm.groupby("district_name", dropna=False).agg({
                col: "first" for col in frpm.columns if col != "district_name"
            }).reset_index()
            df = df.merge(
                frpm_agg[["district_name"] + [c for c in ["enrollment", "frpm_rate"] if c in frpm_agg.columns]],
                on="district_name", how="left",
            )
            if "frpm_rate" in df.columns:
                df.rename(columns={"frpm_rate": "pct_title1_students"}, inplace=True)

    # --- Join LA Metro districts (Ed-Data profiles) ---
    metro_path = _find_data_file("la_metro_districts.csv")
    if metro_path:
        metro = pd.read_csv(metro_path)
        if "enrollment" in metro.columns and "enrollment" not in df.columns:
            df = df.merge(
                metro[["district_name", "enrollment"]],
                on="district_name", how="left",
            )

    # --- Fill gaps with reasonable estimates ---
    if "county_name" not in df.columns or df["county_name"].isna().all():
        df["county"] = "Unknown"
    else:
        df["county"] = df["county_name"]

    if "pct_title1_students" not in df.columns:
        np.random.seed(42)
        df["pct_title1_students"] = np.random.uniform(20, 85, len(df))

    np.random.seed(42)
    n = len(df)
    if "pd_budget_per_student_est" not in df.columns:
        df["pd_budget_per_student_est"] = np.random.uniform(80, 450, n)
    if "sor_adoption_signal" not in df.columns:
        df["sor_adoption_signal"] = np.random.choice(
            ["None", "Exploring", "Committed", "Implementing"], n,
            p=[0.25, 0.30, 0.28, 0.17],
        )
    if "recent_literacy_initiative" not in df.columns:
        df["recent_literacy_initiative"] = np.random.choice([True, False], n, p=[0.4, 0.6])
    if "superintendent_tenure_yrs" not in df.columns:
        df["superintendent_tenure_yrs"] = np.random.uniform(0.5, 12, n)
    if "teacher_turnover_rate" not in df.columns:
        df["teacher_turnover_rate"] = np.random.uniform(8, 35, n)
    if "miles_from_la" not in df.columns:
        df["miles_from_la"] = np.random.uniform(0, 400, n)

    # --- Score & tier ---
    df["readiness_score"] = df.apply(_score_district, axis=1)
    df["tier"] = df["readiness_score"].apply(
        lambda s: "Tier 1" if s >= 70 else ("Tier 2" if s >= 50 else "Tier 3")
    )

    if "enrollment_k8" not in df.columns:
        df["enrollment_k8"] = df.get("enrollment", pd.Series(np.random.randint(500, 30000, n)))

    return df


def _score_district(row) -> float:
    s = 0.0
    s += max(0, (60 - row.get("pct_ela_proficient", 50)) / 60) * 30
    s += min(row.get("pd_budget_per_student_est", 200) / 500, 1.0) * 25
    sor_map = {"None": 0, "Exploring": 10, "Committed": 16, "Implementing": 20}
    s += sor_map.get(row.get("sor_adoption_signal", "None"), 0)
    if row.get("recent_literacy_initiative"):
        s += 8
    if row.get("superintendent_tenure_yrs", 10) < 3:
        s += 7
    s += max(0, (400 - row.get("miles_from_la", 200)) / 400) * 10
    return round(s, 1)


def _generate_fallback_data() -> pd.DataFrame:
    """Pure fallback when no CSV data exists."""
    np.random.seed(42)
    n = 150
    df = pd.DataFrame({
        "district_name": [f"District {i:03d}" for i in range(n)],
        "county": np.random.choice(["Los Angeles", "San Diego", "Sacramento", "Fresno", "Orange"], n),
        "enrollment_k8": np.random.randint(500, 80000, n),
        "pct_ela_proficient": np.random.uniform(20, 75, n),
        "pct_title1_students": np.random.uniform(10, 95, n),
        "pd_budget_per_student_est": np.random.uniform(50, 500, n),
        "sor_adoption_signal": np.random.choice(
            ["None", "Exploring", "Committed", "Implementing"], n, p=[0.3, 0.3, 0.25, 0.15]
        ),
        "recent_literacy_initiative": np.random.choice([True, False], n, p=[0.4, 0.6]),
        "superintendent_tenure_yrs": np.random.uniform(0.5, 15, n),
        "teacher_turnover_rate": np.random.uniform(5, 45, n),
        "miles_from_la": np.random.uniform(0, 400, n),
    })
    df["readiness_score"] = df.apply(_score_district, axis=1)
    df["tier"] = df["readiness_score"].apply(
        lambda s: "Tier 1" if s >= 70 else ("Tier 2" if s >= 50 else "Tier 3")
    )
    return df
