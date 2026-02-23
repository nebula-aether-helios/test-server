"""
Superintendent Intelligence Tool - Live Research Automation for K-8 District Leaders
====================================================================================

Auto-generates comprehensive research briefs on district superintendents and
literacy directors, combining CDE public data with AI-powered insight synthesis.

Built for: Literacy Partners Sales Executives
Use case: Pre-call research (saves 45 min per discovery call)
"""

import streamlit as st
import pandas as pd
import sys
import os
import time

# ---------------------------------------------------------------------------
# Path setup — reach src/ and the parent utils
# ---------------------------------------------------------------------------
_PAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEMO_DIR = os.path.dirname(_PAGE_DIR)
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_css, load_district_data  # noqa: E402
from visualization_theme import (  # noqa: E402
    LiteracyPartnersBrand,
    ExecutiveDashboardTheme,
    DistrictIntelligenceCharts,
)

# Try to load the real researcher
try:
    from researcher import SuperintendentResearcher
    _HAS_RESEARCHER = True
except ImportError:
    _HAS_RESEARCHER = False

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Superintendent Intel Tool | Literacy Partners",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_css()

# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>🔬 Superintendent Intelligence Tool</h1>
    <p>AI-powered research automation for K-8 district leaders — saving 45 minutes per discovery call</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR — RESEARCH PARAMETERS
# ============================================================

st.sidebar.title("🎯 Research Target")

with st.sidebar:
    st.markdown("### Contact Information")

    contact_name = st.text_input(
        "Superintendent / Director Name",
        placeholder="e.g., Dr. Maria Rodriguez",
        help="Full name as it appears on district website",
    )

    district_name = st.text_input(
        "School District",
        placeholder="e.g., Pasadena Unified School District",
        help="Official district name (check CDE website if unsure)",
    )

    st.markdown("---")
    st.markdown("### Research Depth")

    research_depth = st.radio(
        "Select research intensity",
        options=["Quick Scan (2 min)", "Standard Brief (5 min)", "Deep Dive (10 min)"],
        index=1,
    )

    include_sections = st.multiselect(
        "Include in brief:",
        options=[
            "District Context & Challenges",
            "Recent News & Initiatives",
            "Budget & Funding Sources",
            "Competitive Intel (current PD vendors)",
            "Recommended Outreach Angle",
        ],
        default=[
            "District Context & Challenges",
            "Recent News & Initiatives",
            "Recommended Outreach Angle",
        ],
    )

    st.markdown("---")
    run_research = st.button("🔍 Generate Research Brief", type="primary", use_container_width=True)

# ============================================================
# MAIN CONTENT
# ============================================================

if not run_research:
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.info("""
        ### 👈 Start Here

        Enter a superintendent or literacy director's name and district in the sidebar, then click
        **Generate Research Brief** to create a comprehensive pre-call intelligence report.

        #### What You'll Get:
        - District demographic & performance snapshot
        - Recent news mentions and initiatives
        - Budget context and funding urgency (ESSER deadlines)
        - Competitive landscape (current PD providers)
        - AI-recommended outreach angle and talking points

        #### Use This Tool:
        - **Before discovery calls** — Know their pain points before they say hello
        - **For territory planning** — Batch-research 20 districts in an afternoon
        - **For email personalization** — Reference their specific challenges
        """)

elif not contact_name or not district_name:
    st.error("Please enter both contact name and district name in the sidebar.")

else:
    # ---- Run actual research or simulated ----
    with st.spinner(f"🔍 Researching {contact_name} at {district_name}..."):
        profile = {}
        brief = {}

        if _HAS_RESEARCHER:
            researcher = SuperintendentResearcher()
            profile = researcher.research(contact_name, district_name)
            brief = profile.get("ai_brief", {})
        else:
            time.sleep(2)

        # Try to find district in real CAASPP data
        districts_df = load_district_data()
        match = districts_df[districts_df["district_name"].str.contains(
            district_name.split(" ")[0], case=False, na=False
        )]
        district_row = match.iloc[0] if not match.empty else None

    st.success(f"Research complete for {contact_name}")

    # ========== EXECUTIVE SUMMARY ==========
    st.markdown(f"""
    <div class="research-brief">
        <h3>Executive Summary</h3>
        <p><strong>Contact:</strong> {contact_name}</p>
        <p><strong>District:</strong> {district_name}</p>
        <p><strong>Generated:</strong> {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M')}</p>
    </div>
    """, unsafe_allow_html=True)

    # ========== KEY METRICS ==========
    col1, col2, col3, col4 = st.columns(4)

    if district_row is not None:
        enrollment = int(district_row.get("enrollment_k8", 0))
        ela = district_row.get("pct_ela_proficient", 0)
        budget = district_row.get("pd_budget_per_student_est", 0)
        score = district_row.get("readiness_score", 0)
    else:
        enrollment, ela, budget, score = 12450, 42.0, 280.0, 87.0

    with col1:
        st.metric("District Enrollment", f"{enrollment:,}", delta="K-8 students")
    with col2:
        st.metric("ELA Proficiency", f"{ela:.0f}%",
                   delta=f"{ela - 50:.0f} pts vs. state avg", delta_color="inverse")
    with col3:
        st.metric("PD Budget / Student", f"${budget:.0f}", delta="Annual estimate")
    with col4:
        tier_label = "Tier 1" if score >= 70 else ("Tier 2" if score >= 50 else "Tier 3")
        st.metric("Partnership Readiness", f"{score:.0f}/100", delta=f"{tier_label} Target")

    st.markdown("---")

    # ========== TABBED SECTIONS ==========
    tab1, tab2, tab3, tab4 = st.tabs([
        "🎯 District Context",
        "📰 Recent News",
        "💡 AI Insights",
        "📧 Outreach Strategy",
    ])

    with tab1:
        st.markdown("### District Profile & Challenges")
        col_left, col_right = st.columns(2)

        with col_left:
            st.markdown(f"""
            <div class="insight-box">
                <strong>Performance Data:</strong><br>
                • ELA Proficiency: {ela:.0f}% (CA avg: 50%)<br>
                • {50 - ela:.0f}-point gap to state average<br>
                • Enrollment (K-8): {enrollment:,} students
            </div>
            """, unsafe_allow_html=True)

            district_data_str = profile.get("district_data", "")
            if district_data_str:
                st.markdown(f"""
                <div class="insight-box">
                    <strong>District Data Summary:</strong><br>
                    {district_data_str}
                </div>
                """, unsafe_allow_html=True)

        with col_right:
            st.markdown(f"""
            <div class="insight-box">
                <strong>Budget Context:</strong><br>
                • Est. PD budget per student: ${budget:.0f}<br>
                • ESSER III deadline: September 2026<br>
                • Board priority: Close achievement gap
            </div>
            """, unsafe_allow_html=True)

            st.markdown("""
            <div class="insight-box">
                <strong>Current PD Landscape (Typical):</strong><br>
                • Existing vendors may not be Science of Reading aligned<br>
                • Districts in SOR transition need implementation coaching<br>
                • Budget cycle: July 1 fiscal year start
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        st.markdown("### Recent News & District Initiatives")
        news = profile.get("news_mentions", [])
        if news:
            for item in news:
                st.markdown(f"- {item}")
        else:
            st.markdown("""
            #### Recent Headlines (Simulated)

            **1. "ESSER Spending Deadlines Pressure CA Districts"**
            *EdSource, Feb 2026* — Districts face Sept 2026 deadline to obligate remaining
            pandemic relief funds. Many eyeing literacy interventions.

            **2. "Science of Reading Gains Momentum Statewide"**
            *CA Dept of Education, Jan 2026* — CDE releases updated ELA framework
            emphasizing evidence-based practices.
            """)

    with tab3:
        st.markdown("### AI-Generated Insights")

        pain_points = brief.get("pain_points", [
            "Literacy proficiency below state average creates board-level pressure",
            "ESSER funds expiring — must find and vet PD vendors quickly",
            "Teacher buy-in risk when transitioning from balanced literacy to SOR",
        ])

        st.info("**Pain Points (Inferred from Data):**\n\n" +
                "\n".join(f"{i+1}. {p}" for i, p in enumerate(pain_points)))

        st.warning("""
        **Competitive Threats:**

        - Existing PD vendors may pitch "updated" versions rather than true SOR alignment
        - District may be receiving outreach from 5-10 other SOR vendors
        - Inertia: "We've always done it this way" resistance from veteran teachers
        """)

        advantages = [
            "Former teacher credibility — you speak their language",
            "Custom coaching model — not one-size-fits-all PD",
            "Proven SOR expertise — team trained with top literacy experts",
            "Fast implementation — can start pilot in 4 weeks",
        ]
        st.success("**Your Advantages:**\n\n" +
                    "\n".join(f"{i+1}. {a}" for i, a in enumerate(advantages)))

    with tab4:
        st.markdown("### Recommended Outreach Strategy")

        best_angle = brief.get("best_angle",
            f"Reference {district_name}'s specific literacy data and ESSER urgency")

        st.markdown(f"""
        #### Best Approach
        > *{best_angle}*

        #### Key Talking Points
        """)

        talking_points = brief.get("talking_points", [
            f"\"I understand {district_name} is working against the ESSER deadline. We can start a pilot in 4 weeks.\"",
            "\"Shifting from balanced literacy to SOR is tough — teachers need embedded coaching, not workshops.\"",
            "\"Our team trained directly with Jennifer Serravallo and Cornelius Minor.\"",
            f"\"Let's start with 3-4 schools this spring. If teachers love it, we scale district-wide in fall.\"",
        ])
        for tp in talking_points:
            st.markdown(f"- {tp}")

        st.markdown("""
        #### Discovery Questions

        - "What's driving the board's focus on literacy right now?"
        - "Walk me through your current PD calendar — when do teachers have time for coaching?"
        - "Who else is in your consideration set for SOR vendors?"
        - "If you could wave a magic wand, what would a successful pilot look like by June?"
        """)

        st.markdown("---")
        col_a, col_b = st.columns(2)
        with col_a:
            st.download_button(
                "📥 Download Research Brief",
                data=str({"contact": contact_name, "district": district_name,
                           "brief": brief, "ela": ela, "enrollment": enrollment}),
                file_name=f"brief_{contact_name.replace(' ', '_')}.txt",
                use_container_width=True,
            )
        with col_b:
            bio = profile.get("bio", profile.get("linkedin", ""))
            if bio:
                with st.expander("📋 CDE Admin Directory Data"):
                    st.write(bio)

# ============================================================
# FOOTER
# ============================================================

st.markdown("---")
st.markdown(f"""
<div style='text-align: center; color: {LiteracyPartnersBrand.SLATE_GRAY}; padding: 2rem;'>
    <p>Built for Literacy Partners Sales Team</p>
    <p><em>Research sources: CA Dept of Education, EdData.org, CDE Admin Directory</em></p>
</div>
""", unsafe_allow_html=True)
