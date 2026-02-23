"""
District Prioritizer — ML-powered account scoring for K-8 territory planning.
Ranks California districts by partnership readiness using CAASPP, FRPM, and
SOR adoption data.
"""

import streamlit as st
import plotly.express as px
import pandas as pd
import sys
import os

_PAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEMO_DIR = os.path.dirname(_PAGE_DIR)
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_district_data, load_css, COLORS  # noqa: E402
from visualization_theme import (  # noqa: E402
    LiteracyPartnersBrand,
    ExecutiveDashboardTheme,
    add_insight_annotation,
)
try:
    from clv_model import compute_clv  # noqa: E402
    _CLV_AVAILABLE = True
except ImportError:
    _CLV_AVAILABLE = False

st.set_page_config(page_title="District Prioritizer", page_icon="📊", layout="wide")
load_css()

# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>📊 California District Prioritizer</h1>
    <p>ML-powered account scoring — find your Tier 1 targets instantly</p>
</div>
""", unsafe_allow_html=True)

districts = load_district_data()

# CLV enrichment
@st.cache_data(show_spinner=False)
def _get_clv():
    if not _CLV_AVAILABLE:
        return None
    try:
        return compute_clv()
    except Exception:
        return None

clv_df = _get_clv()
if clv_df is not None:
    clv_cols = clv_df[["district_name", "clv_3yr", "churn_probability", "clv_tier"]].copy()
    districts = districts.merge(clv_cols, on="district_name", how="left")
    districts["clv_3yr"] = districts["clv_3yr"].fillna(0).round(0)
    districts["churn_probability"] = districts["churn_probability"].fillna(0.5).round(2)
    districts["clv_tier"] = districts["clv_tier"].fillna("Medium")

# ============================================================
# FILTERS
# ============================================================

st.sidebar.markdown("### Filters")
selected_county = st.sidebar.multiselect(
    "County",
    options=sorted(districts["county"].unique()),
    default=["Los Angeles", "Orange", "Riverside"] if "Los Angeles" in districts["county"].values else [],
)
min_score = st.sidebar.slider("Min Readiness Score", 0, 100, 50)
sor_filter = st.sidebar.multiselect(
    "SOR Adoption Stage",
    options=["None", "Exploring", "Committed", "Implementing"],
    default=["Committed", "Implementing"],
)

filtered = districts[
    (districts["county"].isin(selected_county) if selected_county else True)
    & (districts["readiness_score"] >= min_score)
    & (districts["sor_adoption_signal"].isin(sor_filter) if sor_filter else True)
].sort_values("readiness_score", ascending=False)

# ============================================================
# METRICS
# ============================================================

c1, c2, c3, c4 = st.columns(4)
c1.metric("Districts Found", len(filtered))
c2.metric("Tier 1 Targets", int((filtered["tier"] == "Tier 1").sum()))
c3.metric("Tier 2 Pipeline", int((filtered["tier"] == "Tier 2").sum()))
c4.metric("Avg Readiness", f"{filtered['readiness_score'].mean():.0f}/100")

# ============================================================
# PRIORITY MATRIX
# ============================================================

fig = px.scatter(
    filtered,
    x="pct_ela_proficient",
    y="pd_budget_per_student_est",
    color="tier",
    size="enrollment_k8",
    hover_name="district_name",
    hover_data={"readiness_score": True, "sor_adoption_signal": True, "county": True},
    color_discrete_map={
        "Tier 1": LiteracyPartnersBrand.CRITICAL_RED,
        "Tier 2": LiteracyPartnersBrand.VIBRANT_ORANGE,
        "Tier 3": LiteracyPartnersBrand.LIGHT_BLUE,
    },
    title="District Prioritization Matrix: Need vs. Budget Capacity",
    labels={
        "pct_ela_proficient": "ELA Proficiency % (lower = higher need)",
        "pd_budget_per_student_est": "Estimated PD Budget per Student ($)",
    },
)

fig = ExecutiveDashboardTheme.apply_theme(fig)
fig.update_layout(height=550)

# Add quadrant annotations
if not filtered.empty:
    mid_x = filtered["pct_ela_proficient"].median()
    mid_y = filtered["pd_budget_per_student_est"].median()
    fig.add_hline(y=mid_y, line_dash="dash", line_color=LiteracyPartnersBrand.NEUTRAL_GRAY, opacity=0.4)
    fig.add_vline(x=mid_x, line_dash="dash", line_color=LiteracyPartnersBrand.NEUTRAL_GRAY, opacity=0.4)

    fig.add_annotation(
        x=mid_x - 8, y=mid_y + 40,
        text="<b>High Need + High Budget</b><br>Tier 1 Targets",
        showarrow=False, font=dict(size=11, color=LiteracyPartnersBrand.SUCCESS_GREEN), opacity=0.7,
    )

fig.update_layout(
    annotations=[a for a in fig.layout.annotations] if fig.layout.annotations else [],
)

st.plotly_chart(fig, use_container_width=True)

st.caption("Source: CA Dept of Education CAASPP 2025 | Budget estimates modeled from Title I allocations")

# ============================================================
# PRIORITY TABLE
# ============================================================

st.markdown("### Priority List")
display_cols = ["district_name", "county", "readiness_score", "tier",
                "pct_ela_proficient", "sor_adoption_signal", "enrollment_k8"]
if clv_df is not None:
    display_cols += ["clv_3yr", "churn_probability", "clv_tier"]
st.dataframe(
    filtered[display_cols].head(30).reset_index(drop=True),
    use_container_width=True,
    height=400,
)

csv = filtered[display_cols].to_csv(index=False)
st.download_button(
    "📥 Download Priority List (CSV)",
    data=csv,
    file_name="tier1_district_targets.csv",
    mime="text/csv",
)
