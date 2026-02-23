"""
app.py — Literacy Partners K-8 Sales Intelligence Dashboard
Interactive Streamlit app demonstrating data-driven sales tools.
"""

import streamlit as st
import pandas as pd
import sys
import os

_DEMO_DIR = os.path.dirname(os.path.abspath(__file__))
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_district_data, load_css, COLORS  # noqa: E402
from visualization_theme import LiteracyPartnersBrand  # noqa: E402

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="K-8 Sales Intelligence Dashboard",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "Get Help": "https://github.com/nebula-aether-helios/K-12-Sales-Toolkit",
        "Report a bug": "https://github.com/nebula-aether-helios/K-12-Sales-Toolkit/issues",
        "About": "Built by Ishmael Muhammad for Literacy Partners — Sales Executive Application",
    },
)

load_css()

# ============================================================
# HERO SECTION
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>📚 K-8 Sales Intelligence Dashboard</h1>
    <p>Built for Literacy Partners — By a Former Teacher + Top 10% SDR + Data Scientist</p>
</div>
""", unsafe_allow_html=True)

# Highlight Box
st.markdown("""
<div class="highlight-box">
    <h3 style="color:white; margin:0 0 0.5rem 0">Why this exists</h3>
    <p style="margin:0; font-size:1rem">
    I'm applying for the Sales Executive, K-8 Partnerships role at Literacy Partners.
    Rather than send a resume, I built the tools I'd use on Day 1.
    Every page of this dashboard is a real sales tool — not a demo.
    </p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# KPI ROW
# ============================================================

districts = load_district_data()
col1, col2, col3, col4 = st.columns(4)
with col1:
    t1 = (districts["tier"] == "Tier 1").sum()
    st.metric("Tier 1 Districts", t1, help="Immediate outreach priority")
with col2:
    t2 = (districts["tier"] == "Tier 2").sum()
    st.metric("Tier 2 Districts", t2, help="Nurture pipeline")
with col3:
    total_enrollment = districts["enrollment_k8"].sum()
    st.metric("Students Reachable", f"{total_enrollment / 1e6:.1f}M",
              help="K-8 students in tracked districts")
with col4:
    avg_score = districts["readiness_score"].mean()
    st.metric("Avg Readiness Score", f"{avg_score:.0f}/100",
              help="Average Partnership Readiness Score across all districts")

st.markdown("---")

# ============================================================
# NAVIGATION
# ============================================================

st.markdown("### What Can You Do Here?")

nav_col1, nav_col2, nav_col3 = st.columns(3)

with nav_col1:
    st.markdown(f"""
    <div class="insight-box">
        <strong>📊 District Prioritizer</strong><br>
        Rank CA districts by partnership readiness score.
        Filter by county, SOR stage, and readiness threshold.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="insight-box">
        <strong>🔬 Superintendent Intel</strong><br>
        AI-powered pre-call research in 60 seconds.
        District data + CDE directory + Gemini insights.
    </div>
    """, unsafe_allow_html=True)

with nav_col2:
    st.markdown(f"""
    <div class="insight-box">
        <strong>✉️ Email Generator</strong><br>
        3 personalized email variants per prospect.
        AI-powered with Gemini or template fallback.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="insight-box">
        <strong>📈 Pipeline Tracker</strong><br>
        HubSpot-ready deal health dashboard.
        Funnel, at-risk deals, forecast, rep performance.
    </div>
    """, unsafe_allow_html=True)

with nav_col3:
    st.markdown(f"""
    <div class="insight-box">
        <strong>🥊 Battle Cards</strong><br>
        Competitive positioning and objection handling.
        TCRWP, i-Ready, Amplify, budget, time objections.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="insight-box">
        <strong>🤖 AI Deal Coach</strong><br>
        Chat with an AI sales coach trained on K-8 education
        sales. Objections, strategy, email drafts.
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# FOOTER
# ============================================================

st.markdown(
    f'<div class="footer-note">Built by Ishmael Muhammad | '
    f'<a href="https://github.com/nebula-aether-helios/K-12-Sales-Toolkit">GitHub Repo</a>'
    f'</div>',
    unsafe_allow_html=True,
)

# Sidebar
st.sidebar.image(
    "https://literacypartners.com/wp-content/uploads/2021/09/LP-Logo.png",
    use_container_width=True,
    caption="Built for Literacy Partners",
)
st.sidebar.info("👈 Select a tool from the sidebar to get started.")
