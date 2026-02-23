"""
Personalized Email Generator — AI-powered outreach for K-8 district leaders.
Generates 3 email variants per prospect using Gemini AI or template fallback.
"""

import streamlit as st
import sys
import os

_PAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEMO_DIR = os.path.dirname(_PAGE_DIR)
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_css  # noqa: E402
from visualization_theme import LiteracyPartnersBrand  # noqa: E402

st.set_page_config(page_title="Email Generator", page_icon="✉️", layout="wide")
load_css()

# Try to load the real Gemini-powered generator
_generator_class = None
try:
    outreach_dir = os.path.join(_REPO_ROOT, "03_outreach_automation")
    sys.path.insert(0, outreach_dir)
    from personalized_email_generator import K8EmailGenerator
    _generator_class = K8EmailGenerator
except ImportError:
    pass

# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>✉️ Personalized Email Generator</h1>
    <p>Enter prospect details and get 3 personalized email variants in seconds</p>
</div>
""", unsafe_allow_html=True)

has_ai = _generator_class is not None and os.getenv("GOOGLE_API_KEY")
if has_ai:
    st.success("AI-powered generation active (Gemini key detected).", icon="✅")
else:
    st.info(
        "Showing template previews. Add a `GOOGLE_API_KEY` to `.env` for AI-powered generation.",
        icon="ℹ️",
    )

# ============================================================
# INPUT FORM
# ============================================================

with st.form("email_form"):
    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Contact Name", placeholder="Dr. Jane Smith")
        title = st.text_input("Title", placeholder="Assistant Superintendent of Curriculum")
        district = st.text_input("District", placeholder="Los Angeles Unified School District")
    with col2:
        ela_pct = st.number_input("District ELA Proficiency %", 0, 100, 38)
        sor_stage = st.selectbox(
            "SOR Adoption Stage", ["None", "Exploring", "Committed", "Implementing"],
        )
        pain_point = st.text_input(
            "Key Pain Point", placeholder="Inconsistent SOR implementation",
        )
    submitted = st.form_submit_button("Generate Emails", type="primary")

# ============================================================
# OUTPUT
# ============================================================

if submitted and district:
    st.markdown("---")
    st.markdown(f"### Generated Emails for **{name or '[Name]'}** at **{district}**")

    prospect = {
        "name": name or "[Name]",
        "title": title or "[Title]",
        "district": district,
        "ela_proficiency_pct": ela_pct,
        "sor_stage": sor_stage,
        "pain_point": pain_point or "inconsistent SOR implementation",
        "funding_note": "ESSER III deadline September 2026 — districts seeking PD partners now",
    }

    if has_ai:
        with st.spinner("Generating with Gemini..."):
            gen = _generator_class()
            result = gen.generate(prospect)
            emails = result["variants"]
    else:
        n = prospect["name"]
        d = prospect["district"]
        emails = {
            "subject_first": (
                f"**Subject:** SOR Implementation Support for {d}\n\n"
                f"Hi {n},\n\n"
                f"I saw {d} recently committed to Science of Reading — congratulations on that shift. "
                f"I work with Literacy Partners, and we specialize in exactly the coaching infrastructure "
                f"that makes SOR stick for teachers long-term.\n\n"
                f"Worth 15 minutes to explore?\n\n"
                f"Ishmael Muhammad\n"
                f"*P.S. — I'm a former K-8 teacher. I promise not to waste your time.*"
            ),
            "problem_focused": (
                f"**Subject:** The gap between SOR adoption and teacher confidence\n\n"
                f"Hi {n},\n\n"
                f"With {ela_pct}% ELA proficiency and SOR {sor_stage.lower()}, {d} is at exactly the "
                f"point where implementation quality determines everything — and that's usually a coaching gap.\n\n"
                f"That's Literacy Partners' specialty: ongoing, tailored coaching (not workshops) that "
                f"turns SOR commitment into measurable teacher practice change.\n\n"
                f"Can I show you a 1-pager from a similar district? 15 minutes?\n\n"
                f"Ishmael Muhammad"
            ),
            "peer_story": (
                f"**Subject:** How [Similar District] solved {pain_point or 'teacher resistance to SOR'}\n\n"
                f"Hi {n},\n\n"
                f"A year ago, a district a lot like {d} was dealing with "
                f"{pain_point or 'inconsistent SOR rollout'}. "
                f"They tried workshops. They didn't move the needle.\n\n"
                f"Then they piloted Literacy Partners' ongoing coaching model. "
                f"Year 1: Teacher confidence scores up 40%. Year 2: They expanded district-wide.\n\n"
                f"Would you like to hear how they did it?\n\n"
                f"Ishmael Muhammad"
            ),
        }

    tab1, tab2, tab3 = st.tabs(["Subject-First", "Problem-Focused", "Peer Story"])

    with tab1:
        st.markdown(emails.get("subject_first", ""))
    with tab2:
        st.markdown(emails.get("problem_focused", ""))
    with tab3:
        st.markdown(emails.get("peer_story", ""))

    st.markdown("---")
    st.success("Review and add 1 specific detail before sending. Personalization = higher reply rates.")
