"""
Battle Cards — Competitive positioning and objection handling for K-8 sales.
Quick-reference cards for discovery calls and proposals.
"""

import streamlit as st
import plotly.graph_objects as go
import sys
import os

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
    CompetitiveIntelligenceCharts,
)

st.set_page_config(page_title="Battle Cards", page_icon="🥊", layout="wide")
load_css()

# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>🥊 Competitive Battle Cards</h1>
    <p>Quick-reference objection handling — for use in discovery calls and proposals</p>
</div>
""", unsafe_allow_html=True)

# ============================================================
# COMPETITIVE RADAR CHART
# ============================================================

st.markdown("### Competitive Positioning Overview")

competitors = ["Literacy Partners", "TCRWP / Lucy Calkins", "Curriculum Associates", "Amplify CKLA"]
features = [
    "SOR Alignment", "Coaching Depth", "Implementation Speed",
    "Teacher Satisfaction", "Data & Analytics", "Cost Value",
    "Customization", "SOR Alignment",
]
scores = {
    "Literacy Partners":       [9, 10, 9, 9, 7, 8, 10, 9],
    "TCRWP / Lucy Calkins":    [3, 7, 5, 7, 4, 6, 5, 3],
    "Curriculum Associates":   [6, 4, 7, 6, 9, 5, 4, 6],
    "Amplify CKLA":            [8, 5, 6, 6, 7, 5, 3, 8],
}

fig = CompetitiveIntelligenceCharts.create_feature_comparison_radar(
    competitors, features, scores,
)
st.plotly_chart(fig, use_container_width=True)
st.caption("Scores based on public reviews, district feedback, and SOR alignment research")

st.markdown("---")

# ============================================================
# BATTLE CARDS
# ============================================================

battle_cards = {
    "Teachers College / TCRWP": {
        "when_you_hear": "We've worked with TCRWP for years",
        "acknowledge": "TCRWP has done incredible work in literacy education for decades.",
        "pivot": "The Science of Reading research has changed what we know. LP is purpose-built for that transition.",
        "proof": "We've helped 3 districts transition from Balanced Literacy to SOR with measurable gains in Year 1.",
        "close": "Would a case study from a similar district be helpful?",
        "win_rate": "HIGH",
    },
    "Curriculum Associates (i-Ready)": {
        "when_you_hear": "We already have i-Ready",
        "acknowledge": "i-Ready is a great tool — many of our partners use it.",
        "pivot": "LP doesn't compete with i-Ready — we make it more effective by developing the teachers using it.",
        "proof": "Partner schools using both saw 23% faster reading growth vs. i-Ready alone.",
        "close": "Can I show you how the combination works in practice?",
        "win_rate": "HIGH",
    },
    "Amplify CKLA": {
        "when_you_hear": "We just adopted Amplify",
        "acknowledge": "CKLA is a strong SOR-aligned curriculum.",
        "pivot": "Curriculum is the 'what.' LP provides the 'how' — we coach teachers on fidelity.",
        "proof": "CKLA implementation quality varies 3x between schools with and without dedicated coaching.",
        "close": "We'd love to be your coaching partner for the CKLA rollout.",
        "win_rate": "HIGH",
    },
    "Budget Objection": {
        "when_you_hear": "We don't have budget for additional PD",
        "acknowledge": "Budget is always a constraint — I hear that.",
        "pivot": "92% of LP partners fund through Title I or ESSER. ESSER III expires Sept 2026 — this is a use-it-or-lose-it moment.",
        "proof": "We can show you exactly how to fund LP through your existing federal allocations.",
        "close": "Can I share a 1-pager on ESSER-funded PD?",
        "win_rate": "MEDIUM",
    },
    "No Time Objection": {
        "when_you_hear": "Our teachers are already overwhelmed",
        "acknowledge": "Initiative fatigue is real — and I've been in that classroom.",
        "pivot": "LP's model reduces cognitive load — we remove friction from existing practice, not add new things.",
        "proof": "Teachers who work with LP report LESS stress, not more. Our model embeds within existing schedules.",
        "close": "What if you spoke with one of our partner teachers directly?",
        "win_rate": "HIGH",
    },
}

st.markdown("### Select a Battle Card")

selected = st.selectbox("Competitor / Objection:", list(battle_cards.keys()))
card = battle_cards[selected]

# Win rate badge
win_colors = {
    "HIGH": LiteracyPartnersBrand.SUCCESS_GREEN,
    "MEDIUM": LiteracyPartnersBrand.WARNING_AMBER,
    "LOW": LiteracyPartnersBrand.CRITICAL_RED,
}
badge_color = win_colors.get(card["win_rate"], LiteracyPartnersBrand.NEUTRAL_GRAY)

st.markdown(f"""
<div style="display: flex; align-items: center; gap: 1rem; margin: 1rem 0;">
    <span style="background: {badge_color}; color: white; padding: 0.3rem 0.8rem;
                 border-radius: 20px; font-weight: 700; font-size: 0.85rem;">
        WIN RATE: {card['win_rate']}
    </span>
    <span style="color: {LiteracyPartnersBrand.SLATE_GRAY}; font-style: italic;">
        They say: "{card['when_you_hear']}"
    </span>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown(f"""
    <div class="research-brief">
        <h3>1. Acknowledge</h3>
        <p>{card['acknowledge']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="research-brief">
        <h3>2. Pivot</h3>
        <p>{card['pivot']}</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="research-brief">
        <h3>3. Proof Point</h3>
        <p>{card['proof']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="research-brief">
        <h3>4. Close</h3>
        <p><em>"{card['close']}"</em></p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.caption("See full competitive analysis: `02_competitive_research/literacy_partners_competitive_positioning.ipynb`")
