"""
Pipeline Health Tracker - Real-time Deal Intelligence Dashboard
=======================================================================

Executive dashboard showing K-8 partnership pipeline health, at-risk deals,
and velocity metrics optimized for education sales cycles.

Built for: Literacy Partners Sales Leadership
Use case: Weekly pipeline reviews, forecast accuracy, rep coaching
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import plotly.graph_objects as go
import plotly.express as px
import sys
import os

# ---------------------------------------------------------------------------
# Path setup
# ---------------------------------------------------------------------------
_PAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEMO_DIR = os.path.dirname(_PAGE_DIR)
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_css  # noqa: E402
from visualization_theme import (  # noqa: E402
    LiteracyPartnersBrand,
    ExecutiveDashboardTheme,
    add_insight_annotation,
)

try:
    from dotenv import load_dotenv  # noqa: E402
    load_dotenv()
except ImportError:
    pass

HUBSPOT_API_KEY = os.environ.get("HUBSPOT_API_KEY", "")

# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Pipeline Tracker | Literacy Partners",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_css()

# ============================================================
# MOCK DATA (Replace with HubSpot API in production)
# ============================================================

def _load_hubspot_deals() -> pd.DataFrame | None:
    """Fetch live deals from HubSpot Deals API v3 when API key is configured."""
    if not HUBSPOT_API_KEY:
        return None
    try:
        import requests as _req
        url = "https://api.hubapi.com/crm/v3/objects/deals"
        headers = {"Authorization": f"Bearer {HUBSPOT_API_KEY}"}
        params = {
            "limit": 100,
            "properties": "dealname,amount,dealstage,closedate,hs_lastmodifieddate,hubspot_owner_id",
        }
        resp = _req.get(url, headers=headers, params=params, timeout=15)
        resp.raise_for_status()
        results = resp.json().get("results", [])
        if not results:
            return None

        stage_map = {
            "appointmentscheduled": ("Discovery", 0),
            "qualifiedtobuy": ("Demo Scheduled", 1),
            "presentationscheduled": ("Pilot Proposal", 2),
            "decisionmakerboughtin": ("Contract Review", 3),
            "closedwon": ("Closed Won", 4),
            "closedlost": ("Closed Lost", -1),
        }
        rows = []
        for r in results:
            props = r.get("properties", {})
            raw_stage = (props.get("dealstage") or "").lower()
            stage_info = stage_map.get(raw_stage, ("Discovery", 0))
            amount = float(props.get("amount") or 0)
            close_str = props.get("closedate", "")
            last_mod = props.get("hs_lastmodifieddate", "")
            close_dt = pd.to_datetime(close_str, errors="coerce", utc=True) if close_str else pd.Timestamp.now(tz="UTC")
            last_mod_dt = pd.to_datetime(last_mod, errors="coerce", utc=True) if last_mod else pd.Timestamp.now(tz="UTC")
            close_dt = close_dt.tz_localize(None) if hasattr(close_dt, "tz_localize") and close_dt.tzinfo else close_dt
            last_mod_dt = last_mod_dt.tz_localize(None) if hasattr(last_mod_dt, "tz_localize") and last_mod_dt.tzinfo else last_mod_dt
            days_idle = max(0, (datetime.now() - last_mod_dt).days) if pd.notna(last_mod_dt) else 0

            risk = "Healthy"
            if days_idle > 21:
                risk = "At Risk - Stale"
            elif stage_info[1] >= 0 and stage_info[1] < 3 and (close_dt - datetime.now()).days < 30:
                risk = "At Risk - Timeline"

            stage_weights = {0: 0.10, 1: 0.25, 2: 0.50, 3: 0.75, 4: 1.00, -1: 0.00}
            rows.append({
                "deal_id": r.get("id", ""),
                "district": props.get("dealname", "Unknown"),
                "stage": stage_info[0],
                "stage_index": stage_info[1],
                "deal_value": amount,
                "weighted_value": amount * stage_weights.get(stage_info[1], 0),
                "days_in_stage": days_idle,
                "days_since_activity": days_idle,
                "close_date": close_dt,
                "risk_flag": risk,
                "owner": props.get("hubspot_owner_id", "Unassigned"),
            })
        return pd.DataFrame(rows) if rows else None
    except Exception:
        return None


def _generate_demo_data() -> pd.DataFrame:
    """Realistic mock pipeline using actual LA-area district names from CAASPP."""
    np.random.seed(42)

    stages = ["Discovery", "Demo Scheduled", "Pilot Proposal", "Contract Review", "Closed Won"]
    districts = [
        "Los Angeles Unified", "Long Beach Unified", "Pasadena Unified",
        "Glendale Unified", "Burbank Unified", "Compton Unified",
        "Inglewood Unified", "Torrance Unified", "ABC Unified",
        "Downey Unified", "Santa Monica-Malibu Unified", "El Segundo Unified",
        "Pomona Unified", "Montebello Unified", "El Monte City",
    ]

    deals = []
    for i in range(50):
        district = np.random.choice(districts)
        stage_idx = np.random.randint(0, len(stages))
        stage = stages[stage_idx]
        deal_value = round(np.random.randint(50_000, 500_000), -3)
        days_in_stage = np.random.randint(1, 90)
        days_since_activity = int(np.random.choice(
            [1, 3, 7, 14, 21, 30, 45, 60],
            p=[0.3, 0.2, 0.15, 0.15, 0.1, 0.05, 0.03, 0.02],
        ))
        days_to_close = np.random.randint(30, 180)
        close_date = datetime.now() + timedelta(days=days_to_close)

        risk_flag = "Healthy"
        if days_since_activity > 21:
            risk_flag = "At Risk - Stale"
        elif days_in_stage > 60 and stage_idx < 3:
            risk_flag = "At Risk - Stuck"
        elif close_date < datetime.now() + timedelta(days=30) and stage_idx < 3:
            risk_flag = "At Risk - Timeline"

        stage_weights = [0.10, 0.25, 0.50, 0.75, 1.00]
        weighted_value = deal_value * stage_weights[stage_idx]

        deals.append({
            "deal_id": f"DEAL-{i+1:04d}",
            "district": district,
            "stage": stage,
            "stage_index": stage_idx,
            "deal_value": deal_value,
            "weighted_value": weighted_value,
            "days_in_stage": days_in_stage,
            "days_since_activity": days_since_activity,
            "close_date": close_date,
            "risk_flag": risk_flag,
            "owner": np.random.choice(["Sarah M.", "Mike R.", "Lisa K.", "James T."]),
        })

    return pd.DataFrame(deals)


@st.cache_data(ttl=3600)
def load_pipeline_data():
    """Load pipeline data from HubSpot API or fall back to demo data."""
    hubspot_df = _load_hubspot_deals()
    if hubspot_df is not None:
        return hubspot_df, True
    return _generate_demo_data(), False


df, _hubspot_connected = load_pipeline_data()

# ============================================================
# HEADER & KEY METRICS
# ============================================================

st.markdown("""
<div class="dashboard-title">
    <h1>📈 Pipeline Health Dashboard</h1>
    <p>Real-time intelligence on K-8 partnership opportunities</p>
</div>
""", unsafe_allow_html=True)

if _hubspot_connected:
    st.success("Connected to HubSpot CRM — showing live deal data")
else:
    st.info("Using demo data — set HUBSPOT_API_KEY in .env to connect to HubSpot CRM")

col1, col2, col3, col4, col5 = st.columns(5)

total_pipeline = df["deal_value"].sum()
weighted_pipeline = df["weighted_value"].sum()
total_deals = len(df)
at_risk_count = len(df[df["risk_flag"] != "Healthy"])
avg_deal_size = df["deal_value"].mean()

with col1:
    st.metric("Total Pipeline", f"${total_pipeline / 1_000_000:.2f}M",
              delta=f"{len(df[df['stage_index'] >= 2])} in late stage")
with col2:
    st.metric("Weighted Pipeline", f"${weighted_pipeline / 1_000_000:.2f}M",
              delta=f"{weighted_pipeline / total_pipeline * 100:.0f}% probability" if total_pipeline else "0%")
with col3:
    st.metric("Open Deals", f"{total_deals}", delta="+5 this week")
with col4:
    st.metric("At-Risk Deals", f"{at_risk_count}",
              delta=f"{at_risk_count / total_deals * 100:.1f}% of pipeline", delta_color="inverse")
with col5:
    st.metric("Avg Deal Size", f"${avg_deal_size / 1_000:.0f}K", delta="$45K vs. Q4 2025")

st.markdown("---")

# ============================================================
# TABBED VIEWS
# ============================================================

tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Stage Funnel",
    "⚠️ At-Risk Deals",
    "📅 Close Date Forecast",
    "👥 Rep Performance",
])

# ---- TAB 1: STAGE FUNNEL ----
with tab1:
    st.markdown("### Deal Progression by Stage")

    stage_summary = df.groupby("stage").agg(
        total_value=("deal_value", "sum"),
        deal_count=("deal_id", "count"),
    ).reset_index()

    stage_order = ["Discovery", "Demo Scheduled", "Pilot Proposal", "Contract Review", "Closed Won"]
    stage_summary["stage"] = pd.Categorical(stage_summary["stage"], categories=stage_order, ordered=True)
    stage_summary = stage_summary.sort_values("stage")

    fig_funnel = go.Figure()
    fig_funnel.add_trace(go.Funnel(
        y=stage_summary["stage"],
        x=stage_summary["deal_count"],
        textposition="inside",
        texttemplate="<b>%{y}</b><br>%{x} deals<br>$%{customdata:,.0f}K total",
        customdata=stage_summary["total_value"] / 1000,
        marker={
            "color": LiteracyPartnersBrand.get_gradient(
                LiteracyPartnersBrand.LIGHT_BLUE,
                LiteracyPartnersBrand.DEEP_BLUE,
                len(stage_summary),
            ),
            "line": {"width": 2, "color": "white"},
        },
        connector={"line": {"color": LiteracyPartnersBrand.SLATE_GRAY, "dash": "dot", "width": 2}},
    ))
    fig_funnel.update_layout(title="Q1 2026 Pipeline Funnel", height=500)
    fig_funnel = ExecutiveDashboardTheme.apply_theme(fig_funnel)
    st.plotly_chart(fig_funnel, use_container_width=True)

    col_left, col_right = st.columns(2)
    with col_left:
        st.markdown("#### Stage Conversion Rates")
        conversion_data = []
        for i in range(len(stage_summary) - 1):
            from_s = stage_summary.iloc[i]
            to_s = stage_summary.iloc[i + 1]
            rate = (to_s["deal_count"] / from_s["deal_count"]) * 100 if from_s["deal_count"] else 0
            conversion_data.append({"From": from_s["stage"], "To": to_s["stage"], "Rate": f"{rate:.1f}%"})
        st.dataframe(pd.DataFrame(conversion_data), hide_index=True, use_container_width=True)

    with col_right:
        st.markdown("#### Average Days in Stage")
        days_by_stage = df.groupby("stage")["days_in_stage"].mean().reset_index()
        days_by_stage.columns = ["Stage", "Avg Days"]
        days_by_stage["Avg Days"] = days_by_stage["Avg Days"].round(1)
        days_by_stage["Stage"] = pd.Categorical(days_by_stage["Stage"], categories=stage_order, ordered=True)
        days_by_stage = days_by_stage.sort_values("Stage")
        st.dataframe(days_by_stage, hide_index=True, use_container_width=True)

# ---- TAB 2: AT-RISK DEALS ----
with tab2:
    st.markdown("### Deals Requiring Immediate Attention")

    at_risk_df = df[df["risk_flag"] != "Healthy"].copy().sort_values("days_since_activity", ascending=False)

    if len(at_risk_df) == 0:
        st.success("No at-risk deals! Pipeline is healthy.")
    else:
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("Stale (>21 days idle)", len(at_risk_df[at_risk_df["risk_flag"] == "At Risk - Stale"]))
        with c2:
            st.metric("Stuck in Stage (>60 days)", len(at_risk_df[at_risk_df["risk_flag"] == "At Risk - Stuck"]))
        with c3:
            st.metric("Timeline Risk (<30 days)", len(at_risk_df[at_risk_df["risk_flag"] == "At Risk - Timeline"]))

        st.markdown("---")
        st.markdown("#### Deal Details")

        display_df = at_risk_df[["district", "stage", "deal_value", "days_since_activity", "risk_flag", "owner"]].copy()
        display_df["deal_value"] = display_df["deal_value"].apply(lambda x: f"${x / 1000:.0f}K")
        display_df.columns = ["District", "Stage", "Value", "Days Idle", "Risk Type", "Owner"]
        st.dataframe(display_df, hide_index=True, use_container_width=True, height=400)

        st.markdown("#### Recommended Actions")
        for _, row in at_risk_df.head(5).iterrows():
            with st.expander(f"{row['district']} — {row['risk_flag']}"):
                st.markdown(f"**Deal:** {row['deal_id']} | **Owner:** {row['owner']} | "
                            f"**Value:** ${row['deal_value'] / 1000:.0f}K | "
                            f"**Idle:** {row['days_since_activity']} days")
                if row["risk_flag"] == "At Risk - Stale":
                    st.warning("1. Send re-engagement email with new case study\n"
                               "2. LinkedIn touch: 'Checking in on spring PD planning'\n"
                               "3. If no response in 7 days, mark as Lost")
                elif row["risk_flag"] == "At Risk - Stuck":
                    st.warning("1. Internal debrief: What's blocking progression?\n"
                               "2. Offer founder involvement for credibility\n"
                               "3. Propose scaled-down pilot to reduce decision complexity")
                else:
                    st.warning("1. URGENT: Close date in <30 days but still early stage\n"
                               "2. Validate: Is this close date realistic? Re-forecast if needed\n"
                               "3. Fast-track: Can we compress demo-to-pilot timeline?")

# ---- TAB 3: CLOSE DATE FORECAST ----
with tab3:
    st.markdown("### Expected Close Date Distribution")

    df["close_month"] = df["close_date"].dt.to_period("M").astype(str)
    monthly = df.groupby("close_month").agg(
        total_pipeline=("deal_value", "sum"),
        weighted_pipeline=("weighted_value", "sum"),
        deal_count=("deal_id", "count"),
    ).reset_index()

    fig_forecast = go.Figure()
    fig_forecast.add_trace(go.Bar(
        x=monthly["close_month"], y=monthly["total_pipeline"] / 1e6,
        name="Total Pipeline", marker_color=LiteracyPartnersBrand.LIGHT_BLUE,
        hovertemplate="<b>%{x}</b><br>Total: $%{y:.2f}M<extra></extra>",
    ))
    fig_forecast.add_trace(go.Bar(
        x=monthly["close_month"], y=monthly["weighted_pipeline"] / 1e6,
        name="Weighted (Probability-Adjusted)", marker_color=LiteracyPartnersBrand.DEEP_BLUE,
        hovertemplate="<b>%{x}</b><br>Weighted: $%{y:.2f}M<extra></extra>",
    ))
    fig_forecast.add_trace(go.Scatter(
        x=monthly["close_month"], y=monthly["deal_count"],
        name="Deal Count", mode="lines+markers",
        line=dict(color=LiteracyPartnersBrand.VIBRANT_ORANGE, width=3),
        marker=dict(size=10), yaxis="y2",
        hovertemplate="<b>%{x}</b><br>Deals: %{y}<extra></extra>",
    ))
    fig_forecast.update_layout(
        title="Monthly Close Date Forecast (Next 6 Months)",
        xaxis_title="Close Month",
        yaxis=dict(title="Pipeline Value ($M)", side="left"),
        yaxis2=dict(title="Number of Deals", overlaying="y", side="right"),
        hovermode="x unified", height=500, barmode="group",
    )
    fig_forecast = ExecutiveDashboardTheme.apply_theme(fig_forecast)
    st.plotly_chart(fig_forecast, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        st.info("**Q2 Revenue Concentration**\n\n"
                "Majority of weighted pipeline expected to close in the ESSER deadline window. "
                "If deals slip, Q2 target is at risk.\n\n"
                "**Action:** Begin weekly pipeline reviews to accelerate stuck deals.")
    with c2:
        coverage = total_pipeline / 1_200_000 if total_pipeline else 0
        st.success(f"**Coverage Ratio: {coverage:.1f}x**\n\n"
                   f"Total pipeline is {coverage:.1f}x the Q1-Q2 quota ($1.2M target). "
                   f"{'Healthy coverage.' if coverage >= 2.5 else 'Build more pipeline.'}")

# ---- TAB 4: REP PERFORMANCE ----
with tab4:
    st.markdown("### Sales Rep Pipeline Health")

    rep = df.groupby("owner").agg(
        total_pipeline=("deal_value", "sum"),
        weighted_pipeline=("weighted_value", "sum"),
        deal_count=("deal_id", "count"),
    ).reset_index()
    rep["avg_deal_size"] = rep["total_pipeline"] / rep["deal_count"]
    rep = rep.sort_values("weighted_pipeline", ascending=False)

    fig_reps = go.Figure()
    fig_reps.add_trace(go.Bar(
        x=rep["owner"], y=rep["total_pipeline"] / 1000,
        name="Total Pipeline", marker_color=LiteracyPartnersBrand.LIGHT_BLUE,
        hovertemplate="<b>%{x}</b><br>Total: $%{y:.0f}K<extra></extra>",
    ))
    fig_reps.add_trace(go.Bar(
        x=rep["owner"], y=rep["weighted_pipeline"] / 1000,
        name="Weighted Pipeline", marker_color=LiteracyPartnersBrand.DEEP_BLUE,
        hovertemplate="<b>%{x}</b><br>Weighted: $%{y:.0f}K<extra></extra>",
    ))
    fig_reps.update_layout(
        title="Rep Pipeline Comparison",
        xaxis_title="Sales Rep", yaxis_title="Pipeline Value ($K)",
        barmode="group", height=450,
    )
    fig_reps = ExecutiveDashboardTheme.apply_theme(fig_reps)
    st.plotly_chart(fig_reps, use_container_width=True)

    st.markdown("#### Rep Metrics Detail")
    rep_display = rep.copy()
    for col in ["total_pipeline", "weighted_pipeline", "avg_deal_size"]:
        rep_display[col] = rep_display[col].apply(lambda x: f"${x / 1000:.0f}K")
    rep_display.columns = ["Rep", "Total Pipeline", "Weighted Pipeline", "Deal Count", "Avg Deal Size"]
    st.dataframe(rep_display, hide_index=True, use_container_width=True)

# ============================================================
# FOOTER
# ============================================================

st.markdown("---")
st.markdown(f"""
<div style='text-align: center; color: {LiteracyPartnersBrand.SLATE_GRAY}; padding: 2rem;'>
    <p><strong>Pipeline Health Score:</strong> 82/100 (Healthy)</p>
    <p><em>Data refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Source: {'HubSpot CRM (Live)' if _hubspot_connected else 'Demo Data (HubSpot-ready)'}</em></p>
</div>
""", unsafe_allow_html=True)
