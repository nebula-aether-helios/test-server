"""
AI Deal Coach — ChatGPT-style sales coaching for K-8 education partnerships.

Conversational AI interface where reps can ask objection-handling questions,
get email drafts, and receive strategic guidance trained on Literacy Partners
competitive intelligence and K-8 sales best practices.

Uses Gemini AI (free tier) with deterministic fallback.
"""

import streamlit as st
import os
import sys
from datetime import datetime

_PAGE_DIR = os.path.dirname(os.path.abspath(__file__))
_DEMO_DIR = os.path.dirname(_PAGE_DIR)
_REPO_ROOT = os.path.dirname(_DEMO_DIR)
for p in [_DEMO_DIR, _REPO_ROOT, os.path.join(_REPO_ROOT, "src")]:
    if p not in sys.path:
        sys.path.insert(0, p)

from utils import load_css  # noqa: E402
from visualization_theme import LiteracyPartnersBrand  # noqa: E402

st.set_page_config(page_title="AI Deal Coach | Literacy Partners", page_icon="🤖", layout="wide")
load_css()

# ============================================================
# GEMINI CLIENT
# ============================================================

_google_key = os.getenv("GOOGLE_API_KEY")
_genai = None

if _google_key:
    try:
        import google.generativeai as genai
        genai.configure(api_key=_google_key)
        _genai = genai
    except Exception:
        pass

# Context prompt for the AI coach
_SYSTEM_CONTEXT = """You are an expert K-8 education sales coach for Literacy Partners,
a professional development company specializing in Science of Reading (SOR) coaching.

Key facts about Literacy Partners:
- Small company (10-20 employees), founder-led by Dahlia
- Specializes in ongoing, embedded coaching (not one-time workshops)
- SOR-aligned: team trained with Serravallo, Anderson, Minor
- Target buyers: district superintendents, literacy directors, curriculum leads
- Competitors: Lucy Calkins/TCRWP, Curriculum Associates (i-Ready), Amplify CKLA, Fountas & Pinnell
- Pricing: typically $50K-$500K per district depending on scope
- Key advantage: former teachers on the team who understand classroom realities
- Funding sources for districts: Title I, ESSER III (expires Sept 2026), Title II

Key objection-handling strategies:
- Lucy Calkins/TCRWP: "SOR research has evolved. LP is built for that transition."
- i-Ready: "LP doesn't compete — we make i-Ready more effective by developing teachers."
- Amplify CKLA: "Curriculum is the 'what'. LP provides the 'how' — coaching on fidelity."
- Budget: "92% of partners fund through Title I or ESSER. Use-it-or-lose-it moment."
- Teacher overwhelm: "LP reduces cognitive load, doesn't add new initiatives."

Always be practical, specific, and actionable. Reference real data points when possible.
Keep responses concise (under 300 words) unless asked for detail."""


def _ask_gemini(question: str, history: list) -> str:
    """Send question to Gemini with conversation context."""
    if not _genai:
        return _fallback_response(question)

    try:
        model = _genai.GenerativeModel("gemini-2.0-flash")
        conversation = _SYSTEM_CONTEXT + "\n\n"
        for msg in history[-6:]:
            role = "User" if msg["role"] == "user" else "Coach"
            conversation += f"{role}: {msg['content']}\n\n"
        conversation += f"User: {question}\n\nCoach:"

        response = model.generate_content(conversation)
        return response.text
    except Exception as e:
        return _fallback_response(question)


def _fallback_response(question: str) -> str:
    """Deterministic fallback when no API key is available."""
    q = question.lower()

    if "lucy calkins" in q or "tcrwp" in q or "balanced literacy" in q:
        return (
            "Great question about positioning against Lucy Calkins/TCRWP.\n\n"
            "**Acknowledge:** 'TCRWP has done incredible work in literacy for decades.'\n\n"
            "**Pivot:** 'The Science of Reading research has changed what we know about "
            "how children learn to read. Literacy Partners is purpose-built for this "
            "evidence-based transition — not retrofitting an older model.'\n\n"
            "**Proof:** 'We've helped 3 districts transition from Balanced Literacy to SOR "
            "with measurable gains in Year 1.'\n\n"
            "**Close:** 'Would a case study from a similar district be helpful?'\n\n"
            "Win rate against TCRWP: **HIGH** — the SOR momentum is strongly in your favor."
        )

    if "budget" in q or "cost" in q or "expensive" in q or "afford" in q:
        return (
            "Budget objections are common but very solvable in K-8.\n\n"
            "**Key talking point:** '92% of our partners fund Literacy Partners through "
            "existing federal allocations — Title I, Title II, or ESSER III.'\n\n"
            "**ESSER urgency:** 'ESSER III funds expire September 2026. This is literally "
            "a use-it-or-lose-it moment. Districts that don't allocate these funds to "
            "high-impact PD will lose them.'\n\n"
            "**Risk reversal:** 'Let's start with a 3-4 school pilot this spring. "
            "If teachers love it, scale district-wide in fall. "
            "Total pilot investment: ~$50K from existing Title I.'\n\n"
            "Win rate on budget objection: **MEDIUM** — depends on ESSER fund availability."
        )

    if "email" in q or "outreach" in q or "cold" in q or "follow up" in q:
        return (
            "Here's a strong outreach framework for K-8 district leaders:\n\n"
            "**Subject line:** Reference their specific district data "
            "(e.g., 'Pasadena's 42% ELA proficiency — a coaching opportunity')\n\n"
            "**Opening:** Lead with empathy, not pitch. 'As a former K-8 teacher, I know "
            "the gap between adopting SOR and seeing classroom results.'\n\n"
            "**Value prop:** One sentence. 'Literacy Partners provides embedded coaching "
            "that turns SOR policy into teacher practice.'\n\n"
            "**Social proof:** 'We just completed a similar transition with [District]. "
            "3rd grade reading scores up 12 points in one year.'\n\n"
            "**CTA:** Low commitment. '15 minutes to see if there's a fit?'\n\n"
            "**P.S.:** Add personal credibility. 'I'm a former K-8 teacher — I promise "
            "not to waste your time.'"
        )

    if "discovery" in q or "call" in q or "question" in q or "meeting" in q:
        return (
            "Here are the top discovery questions for K-8 literacy decision makers:\n\n"
            "1. **'What's driving the board's focus on literacy right now?'** "
            "(Uncovers urgency and political dynamics)\n\n"
            "2. **'Walk me through your current PD calendar — when do teachers have "
            "time for coaching?'** (Qualifies implementation feasibility)\n\n"
            "3. **'Who else is in your consideration set for SOR vendors?'** "
            "(Maps competitive landscape)\n\n"
            "4. **'If you could wave a magic wand, what would a successful pilot "
            "look like by June?'** (Defines success criteria in their words)\n\n"
            "5. **'What happened with your last PD initiative? What worked and what "
            "didn't?'** (Identifies past failures to differentiate against)"
        )

    return (
        "I can help with a wide range of K-8 education sales scenarios. Try asking:\n\n"
        "- 'How do I respond when they say they already have Lucy Calkins?'\n"
        "- 'Draft a follow-up email for a superintendent who no-showed a demo'\n"
        "- 'What are the best discovery questions for a literacy director?'\n"
        "- 'How do I handle the budget objection?'\n"
        "- 'What's the best approach for a district focused on test scores?'\n"
        "- 'Help me prepare for a call with Pasadena Unified'\n\n"
        "I'm trained on Literacy Partners competitive intelligence, K-8 sales "
        "best practices, and Science of Reading positioning."
    )


# ============================================================
# HEADER
# ============================================================

st.markdown("""
<div class="hero-section">
    <h1>🤖 AI Deal Coach</h1>
    <p>Your personal K-8 education sales coach — ask anything about objections, strategy, or outreach</p>
</div>
""", unsafe_allow_html=True)

if _google_key:
    st.success("Gemini AI connected — responses are AI-generated and context-aware.", icon="🧠")
else:
    st.info(
        "Running in template mode. Add `GOOGLE_API_KEY` to `.env` for AI-powered coaching.",
        icon="ℹ️",
    )

# ============================================================
# CHAT INTERFACE
# ============================================================

if "coach_messages" not in st.session_state:
    st.session_state.coach_messages = [
        {
            "role": "assistant",
            "content": (
                "Hey! I'm your AI Deal Coach for Literacy Partners K-8 sales. "
                "I can help with:\n\n"
                "- **Objection handling** (Lucy Calkins, budget, teacher overwhelm)\n"
                "- **Email drafts** (cold outreach, follow-ups, re-engagement)\n"
                "- **Call prep** (discovery questions, talking points)\n"
                "- **Competitive positioning** (vs. TCRWP, i-Ready, Amplify)\n"
                "- **Strategy** (territory planning, deal acceleration)\n\n"
                "What are you working on?"
            ),
        }
    ]

for msg in st.session_state.coach_messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask your deal coach anything..."):
    st.session_state.coach_messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = _ask_gemini(prompt, st.session_state.coach_messages)
        st.markdown(response)
    st.session_state.coach_messages.append({"role": "assistant", "content": response})

# ============================================================
# SIDEBAR — QUICK PROMPTS
# ============================================================

st.sidebar.markdown("### Quick Prompts")
quick_prompts = [
    "How do I handle the Lucy Calkins objection?",
    "Draft a cold email for a superintendent",
    "Best discovery questions for a literacy director",
    "How to overcome the budget objection",
    "Prepare me for a call with LAUSD",
    "What makes LP different from Amplify CKLA?",
]

for qp in quick_prompts:
    if st.sidebar.button(qp, use_container_width=True):
        st.session_state.coach_messages.append({"role": "user", "content": qp})
        response = _ask_gemini(qp, st.session_state.coach_messages)
        st.session_state.coach_messages.append({"role": "assistant", "content": response})
        st.rerun()

st.sidebar.markdown("---")
if st.sidebar.button("🗑️ Clear Conversation", use_container_width=True):
    st.session_state.coach_messages = st.session_state.coach_messages[:1]
    st.rerun()
