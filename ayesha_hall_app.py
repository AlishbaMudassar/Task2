"""
app.py — Ayesha Hall Assistant, UET Taxila
Beautiful Streamlit UI with warm hostel-themed design.
Run: streamlit run app.py
"""

from __future__ import annotations
import streamlit as st
from dialogue_manager import DialogueManager, Turn
import mock_backend

st.set_page_config(
    page_title="Ayesha Hall Assistant · UET Taxila",
    page_icon="🕌",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Google Fonts ───────────────────────────────────────────────────────────
st.markdown("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
""", unsafe_allow_html=True)

# ── Full CSS Design System ─────────────────────────────────────────────────
st.markdown("""
<style>
/* ═══════════════════════════════════════════════════════════
   TOKENS
═══════════════════════════════════════════════════════════ */
:root {
  --cream:       #FBF6EE;
  --cream-deep:  #F0E8DC;
  --white:       #FFFFFF;
  --maroon:      #7B2D2D;
  --maroon-mid:  #9B3A3A;
  --maroon-pale: #F5EAEA;
  --gold:        #C8922A;
  --gold-pale:   #FBF3E2;
  --sage:        #3A5A47;
  --sage-pale:   #E6EFE9;
  --terracotta:  #C96B42;
  --terra-pale:  #FAF0EA;
  --ink:         #2D2520;
  --ink-soft:    #6B5D55;
  --ink-muted:   #9B8F89;
  --border:      #E2D5C8;
  --border-dark: #C8B9A8;
  --shadow-sm:   0 1px 4px rgba(45,37,32,.08);
  --shadow-md:   0 4px 16px rgba(45,37,32,.10);
  --shadow-lg:   0 8px 32px rgba(45,37,32,.12);
  --radius-sm:   6px;
  --radius-md:   12px;
  --radius-lg:   20px;
}

/* ═══════════════════════════════════════════════════════════
   RESET
═══════════════════════════════════════════════════════════ */
#MainMenu, footer, header { visibility: hidden; }
.stApp { background: var(--cream); }
[data-testid="stHeader"] { background: transparent; }

html, body, [class*="css"] {
  font-family: 'Inter', sans-serif;
  color: var(--ink);
}

/* ═══════════════════════════════════════════════════════════
   HERO HEADER
═══════════════════════════════════════════════════════════ */
.hero {
  background: linear-gradient(135deg, #7B2D2D 0%, #9B3A3A 50%, #C96B42 100%);
  border-radius: var(--radius-lg);
  padding: 2.5rem 2rem 2rem;
  margin-bottom: 1.5rem;
  position: relative;
  overflow: hidden;
}
.hero::before {
  content: '';
  position: absolute; inset: 0;
  background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.04'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
}
.hero-badge {
  display: inline-block;
  background: rgba(255,255,255,0.18);
  border: 1px solid rgba(255,255,255,0.30);
  border-radius: 20px;
  padding: 4px 14px;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.10em;
  text-transform: uppercase;
  color: rgba(255,255,255,0.90);
  margin-bottom: 0.9rem;
}
.hero-title {
  font-family: 'Playfair Display', serif;
  font-size: 2.4rem;
  font-weight: 700;
  color: #FFFFFF;
  margin: 0 0 0.25rem;
  line-height: 1.15;
  text-shadow: 0 2px 8px rgba(0,0,0,0.18);
}
.hero-sub {
  font-size: 1.0rem;
  color: rgba(255,255,255,0.80);
  margin: 0 0 1.5rem;
}
.hero-chips {
  display: flex; flex-wrap: wrap; gap: 8px;
}
.chip {
  background: rgba(255,255,255,0.16);
  border: 1px solid rgba(255,255,255,0.28);
  border-radius: 20px;
  padding: 5px 13px;
  font-size: 0.78rem;
  font-weight: 500;
  color: rgba(255,255,255,0.92);
  cursor: default;
  transition: background 0.2s;
}
.chip:hover { background: rgba(255,255,255,0.26); }

/* ═══════════════════════════════════════════════════════════
   CHAT BUBBLES
═══════════════════════════════════════════════════════════ */
[data-testid="stChatMessage"] {
  background: transparent !important;
  padding: 0.15rem 0;
}

/* Bot bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"])
[data-testid="stChatMessageContent"] {
  background: var(--white);
  border: 1px solid var(--border);
  border-radius: 4px 18px 18px 18px;
  padding: 0.85rem 1.1rem;
  box-shadow: var(--shadow-sm);
}

/* User bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
[data-testid="stChatMessageContent"] {
  background: linear-gradient(135deg, var(--maroon) 0%, var(--maroon-mid) 100%);
  border-radius: 18px 4px 18px 18px;
  padding: 0.85rem 1.1rem;
  box-shadow: var(--shadow-sm);
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
[data-testid="stChatMessageContent"] p,
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"])
[data-testid="stChatMessageContent"] * {
  color: white !important;
}

/* Avatar size */
[data-testid="stChatMessageAvatarAssistant"],
[data-testid="stChatMessageAvatarUser"] {
  width: 36px !important; height: 36px !important;
  font-size: 1.1rem !important;
}

/* ═══════════════════════════════════════════════════════════
   INTENT BADGE
═══════════════════════════════════════════════════════════ */
.intent-badge {
  display: inline-flex; align-items: center; gap: 5px;
  background: var(--gold-pale);
  border: 1px solid #E8C878;
  border-radius: 20px;
  padding: 2px 10px;
  font-size: 0.72rem;
  font-weight: 500;
  color: var(--gold);
  margin-top: 6px;
}

/* ═══════════════════════════════════════════════════════════
   SIDEBAR
═══════════════════════════════════════════════════════════ */
[data-testid="stSidebar"] {
  background: var(--white) !important;
  border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] > div:first-child {
  padding: 1.5rem 1rem;
}

.sidebar-hall-name {
  font-family: 'Playfair Display', serif;
  font-size: 1.4rem;
  font-weight: 700;
  color: var(--maroon);
  margin: 0 0 2px;
}
.sidebar-univ {
  font-size: 0.78rem;
  color: var(--ink-muted);
  margin: 0 0 1rem;
  letter-spacing: 0.04em;
}
.sidebar-divider {
  height: 1px;
  background: var(--border);
  margin: 1rem 0;
}

/* ── Room cards ─────────────────────────────────────────────────── */
.room-card {
  background: var(--cream);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 10px 12px;
  margin-bottom: 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.room-card-left {
  display: flex; align-items: center; gap: 8px;
}
.room-icon {
  width: 30px; height: 30px;
  border-radius: 8px;
  background: var(--maroon-pale);
  display: flex; align-items: center; justify-content: center;
  font-size: 0.9rem;
}
.room-num {
  font-weight: 600; font-size: 0.88rem; color: var(--ink);
}
.room-note {
  font-size: 0.70rem; color: var(--ink-muted);
}
.fee-badge {
  font-size: 0.68rem; font-weight: 600;
  padding: 3px 8px; border-radius: 20px;
}
.fee-paid { background: var(--sage-pale); color: var(--sage); }
.fee-unpaid { background: #FDECEA; color: #C0392B; }

/* ── Quick-help section label ───────────────────────────────────── */
.section-label {
  font-size: 0.70rem;
  font-weight: 600;
  letter-spacing: 0.10em;
  text-transform: uppercase;
  color: var(--ink-muted);
  margin: 0 0 8px;
}

/* ── Debug panel ────────────────────────────────────────────────── */
.debug-panel {
  background: var(--cream);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 12px;
  font-size: 0.75rem;
}
.debug-row {
  display: flex; justify-content: space-between;
  padding: 3px 0;
  border-bottom: 1px dashed var(--border);
}
.debug-row:last-child { border-bottom: none; }
.debug-key { color: var(--ink-muted); }
.debug-val { font-weight: 600; color: var(--maroon); font-family: monospace; font-size: 0.72rem; }

/* ═══════════════════════════════════════════════════════════
   CHAT INPUT
═══════════════════════════════════════════════════════════ */
[data-testid="stChatInput"] {
  border: 1.5px solid var(--border-dark) !important;
  border-radius: var(--radius-md) !important;
  background: var(--white) !important;
}
[data-testid="stChatInput"]:focus-within {
  border-color: var(--maroon) !important;
  box-shadow: 0 0 0 3px var(--maroon-pale) !important;
}

/* ═══════════════════════════════════════════════════════════
   BUTTONS
═══════════════════════════════════════════════════════════ */
.stButton > button {
  background: var(--maroon) !important;
  color: white !important;
  border: none !important;
  border-radius: var(--radius-sm) !important;
  font-family: 'Inter', sans-serif !important;
  font-weight: 500 !important;
  padding: 0.45rem 1rem !important;
  font-size: 0.85rem !important;
  box-shadow: var(--shadow-sm) !important;
  transition: background 0.2s, box-shadow 0.2s !important;
}
.stButton > button:hover {
  background: var(--maroon-mid) !important;
  box-shadow: var(--shadow-md) !important;
}

/* ═══════════════════════════════════════════════════════════
   QUICK-ACTION PILLS (click-to-type)
═══════════════════════════════════════════════════════════ */
.qa-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 6px;
  margin-bottom: 0.5rem;
}
.qa-pill {
  background: var(--white);
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  padding: 7px 10px;
  font-size: 0.76rem;
  font-weight: 500;
  color: var(--ink);
  display: flex; align-items: center; gap: 6px;
}

/* ═══════════════════════════════════════════════════════════
   FOOTER
═══════════════════════════════════════════════════════════ */
.footer {
  text-align: center;
  font-size: 0.74rem;
  color: var(--ink-muted);
  padding: 1.2rem 0 0.4rem;
  border-top: 1px solid var(--border);
  margin-top: 1.5rem;
}
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────────────────────────────────
if "dm" not in st.session_state:
    st.session_state.dm = DialogueManager()
if "greeted" not in st.session_state:
    st.session_state.dm.state.history.append(Turn(
        role="bot",
        text=(
            "**Walaikum Assalam! 👋 Welcome to Ayesha Hall Assistant.**\n\n"
            "I'm here to help with anything hostel-related:\n"
            "- 🍽️ Mess timings & menu\n"
            "- 📝 Leave applications\n"
            "- 🔧 Room complaints\n"
            "- 🏢 Warden contact\n"
            "- 📶 Wi-Fi issues\n"
            "- 🚪 Gate timings & visitor policy\n\n"
            "What can I help you with today?"
        ),
    ))
    st.session_state.greeted = True

dm: DialogueManager = st.session_state.dm


# ─────────────────────────────────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding-bottom:0.5rem;">
      <div style="font-size:2.5rem; margin-bottom:0.3rem;">🕌</div>
      <div class="sidebar-hall-name">Ayesha Hall</div>
      <div class="sidebar-univ">UNIVERSITY OF ENGINEERING & TECHNOLOGY TAXILA</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<div class='sidebar-divider'></div>", unsafe_allow_html=True)

    if st.button("🔄  Start New Conversation", use_container_width=True):
        dm.reset()
        st.session_state.pop("greeted", None)
        st.rerun()

    st.markdown("<div class='sidebar-divider'></div>", unsafe_allow_html=True)

    # ── Room status cards ───────────────────────────────────────────────
    st.markdown("<div class='section-label'>Sample room numbers to try</div>", unsafe_allow_html=True)

    complaint_icons = {"fan": "💨", "water": "💧", "light": "💡", "geyser": "🚿"}
    for room_no in mock_backend.list_demo_rooms():
        room = mock_backend.lookup_room(room_no)
        fee_cls  = "fee-paid" if room["fee_status"] == "Paid" else "fee-unpaid"
        note     = ""
        if room["open_complaint"]:
            note = f"<div class='room-note'>⚠ Open complaint</div>"
        else:
            note = f"<div class='room-note'>No issues</div>"

        st.markdown(f"""
        <div class="room-card">
          <div class="room-card-left">
            <div class="room-icon">🚪</div>
            <div>
              <div class="room-num">Room {room['room']}</div>
              {note}
            </div>
          </div>
          <span class="fee-badge {fee_cls}">{room['fee_status']}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<div class='sidebar-divider'></div>", unsafe_allow_html=True)

    # ── Live debug panel ────────────────────────────────────────────────
    st.markdown("<div class='section-label'>Conversation state (live)</div>", unsafe_allow_html=True)
    dbg = dm.get_debug_info()

    def fmt(v):
        if v is None or v == [] or v == {}: return "—"
        if isinstance(v, list): return ", ".join(v) or "—"
        if isinstance(v, dict): return str(v) if v else "—"
        return str(v)

    st.markdown(f"""
    <div class="debug-panel">
      <div class="debug-row">
        <span class="debug-key">Active intent</span>
        <span class="debug-val">{fmt(dbg['active_intent'])}</span>
      </div>
      <div class="debug-row">
        <span class="debug-key">Pending slots</span>
        <span class="debug-val">{fmt(dbg['pending_slots'])}</span>
      </div>
      <div class="debug-row">
        <span class="debug-key">Collected slots</span>
        <span class="debug-val">{fmt(dbg['collected_slots'])}</span>
      </div>
      <div class="debug-row">
        <span class="debug-key">Turn count</span>
        <span class="debug-val">{dbg['turn_count']}</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        "<div style='font-size:0.7rem; color:var(--ink-muted); margin-top:6px;'>"
        "Watch active_intent fill as you ask a question, then clear once resolved."
        "</div>",
        unsafe_allow_html=True,
    )


# ─────────────────────────────────────────────────────────────────────────
# HERO HEADER
# ─────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-badge">🎓 UET Taxila · Hostel Services</div>
  <div class="hero-title">Ayesha Hall Assistant</div>
  <div class="hero-sub">Your 24/7 hostel helpdesk — fast answers, no waiting</div>
  <div class="hero-chips">
    <span class="chip">🍽️ Mess Timing</span>
    <span class="chip">📝 Apply Leave</span>
    <span class="chip">🔧 Room Issue</span>
    <span class="chip">🏢 Warden Contact</span>
    <span class="chip">📶 Wi-Fi Help</span>
    <span class="chip">🚪 Gate Timing</span>
    <span class="chip">💳 Hostel Fee</span>
  </div>
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────
# CHAT TRANSCRIPT
# ─────────────────────────────────────────────────────────────────────────
for turn in dm.get_history():
    is_user = turn.role == "user"
    avatar  = "🧕" if is_user else "🕌"
    role    = "user" if is_user else "assistant"

    with st.chat_message(role, avatar=avatar):
        st.markdown(turn.text)
        if is_user and turn.intent:
            clean = (
                turn.intent
                .replace("__resolved", " ✓")
                .replace("__awaiting_slot", " ⋯")
            )
            conf = f"{turn.confidence*100:.0f}%" if turn.confidence else "—"
            st.markdown(
                f"<span class='intent-badge'>🎯 {clean} · {conf}</span>",
                unsafe_allow_html=True,
            )


# ─────────────────────────────────────────────────────────────────────────
# CHAT INPUT
# ─────────────────────────────────────────────────────────────────────────
user_input = st.chat_input("Type your question — e.g. 'mess timing' or 'I want to apply for leave'…")

if user_input:
    with st.chat_message("user", avatar="🧕"):
        st.markdown(user_input)

    reply = dm.handle_message(user_input)

    with st.chat_message("assistant", avatar="🕌"):
        st.markdown(reply)

    st.rerun()


# ─────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
  Ayesha Hall Assistant · UET Taxila &nbsp;·&nbsp;
  Rule-based NLP · Multi-turn context tracking · No external API required
</div>
""", unsafe_allow_html=True)
