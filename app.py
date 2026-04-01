"""
Personal Dashboard for Oqilbek
A special, private, and interactive daily companion.
"""

import streamlit as st
import requests
import datetime

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Oqilbek's Space 💙",
    page_icon="💙",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  TELEGRAM CONFIG  (replace with real values)
# ─────────────────────────────────────────────
TOKEN   = "YOUR_TOKEN"
CHAT_ID = "YOUR_CHAT_ID"


def send_message(text: str) -> bool:
    """Send a message via Telegram Bot API."""
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
        payload = {"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"}
        r = requests.post(url, data=payload, timeout=5)
        return r.status_code == 200
    except Exception:
        return False


# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
def init_state():
    defaults = {
        "page": "home",
        "day_selected": None,
        "cartoon_sent": False,
        "checklist": {
            "💧 Drink water": False,
            "🌿 Take a break": False,
            "😌 Relax for a few minutes": False,
            "😊 Smile": False,
        },
        "special_open": False,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


# ─────────────────────────────────────────────
#  CSS
# ─────────────────────────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800&family=Playfair+Display:ital,wght@0,700;1,700&display=swap');

:root {
    --pink:   #f2a7c3;
    --pink2:  #fce4ec;
    --blue:   #90caf9;
    --blue2:  #e3f2fd;
    --purple: #ce93d8;
    --card:   #ffffff;
    --bg:     #fdf4f9;
    --text:   #3d2c4e;
    --sub:    #8a7a9b;
    --border: #f0d9eb;
    --shadow: 0 6px 28px rgba(180,120,200,0.13);
    --r:      18px;
}

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif !important;
    background: var(--bg) !important;
    color: var(--text) !important;
}

.stApp {
    background: linear-gradient(160deg, #fdf4f9 0%, #eaf4fd 60%, #fdf4f9 100%) !important;
}

/* Hide streamlit chrome */
#MainMenu, footer, header, .stDeployButton { visibility: hidden; }

/* ── Cards ── */
.oq-card {
    background: var(--card);
    border-radius: var(--r);
    padding: 1.6rem 1.8rem;
    box-shadow: var(--shadow);
    border: 1.5px solid var(--border);
    margin-bottom: 1.2rem;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
}
.oq-card:hover { transform: translateY(-3px); box-shadow: 0 10px 36px rgba(180,120,200,0.18); }

/* ── Welcome hero ── */
.hero {
    background: linear-gradient(135deg, #f8bbd0 0%, #bbdefb 100%);
    border-radius: 24px;
    padding: 2.4rem 2rem;
    text-align: center;
    margin-bottom: 1.8rem;
    border: none;
    box-shadow: var(--shadow);
}
.hero-name {
    font-family: 'Playfair Display', serif;
    font-size: 2.6rem;
    color: #5c3d6e;
    margin-bottom: 0.3rem;
    line-height: 1.2;
}
.hero-sub {
    font-size: 1.02rem;
    color: #7a5a8a;
    line-height: 1.6;
    max-width: 480px;
    margin: 0 auto;
}

/* ── Nav cards ── */
.nav-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1rem;
    margin-bottom: 1.5rem;
}
.nav-card {
    background: white;
    border-radius: 16px;
    padding: 1.4rem 1rem;
    text-align: center;
    cursor: pointer;
    border: 2px solid var(--border);
    box-shadow: var(--shadow);
    transition: all 0.18s ease;
}
.nav-card:hover { transform: translateY(-4px); border-color: var(--pink); }
.nav-card .nav-icon { font-size: 2.2rem; margin-bottom: 0.4rem; }
.nav-card .nav-label { font-weight: 700; font-size: 0.95rem; color: var(--text); }

/* ── Section title ── */
.sec-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.7rem;
    color: var(--text);
    margin-bottom: 0.2rem;
}
.sec-sub { color: var(--sub); font-size: 0.95rem; margin-bottom: 1.2rem; }

/* ── Day buttons ── */
.stButton > button {
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
    border-radius: 14px !important;
    padding: 0.6rem 1.4rem !important;
    font-size: 1rem !important;
    border: 2px solid var(--border) !important;
    background: white !important;
    color: var(--text) !important;
    box-shadow: 0 2px 10px rgba(180,120,200,0.1) !important;
    transition: all 0.15s !important;
    width: 100%;
}
.stButton > button:hover {
    border-color: var(--pink) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 18px rgba(242,167,195,0.3) !important;
}

/* ── Day response pill ── */
.day-response {
    background: linear-gradient(135deg, #fce4ec, #e3f2fd);
    border-radius: 14px;
    padding: 1.2rem 1.4rem;
    font-size: 1.05rem;
    font-weight: 600;
    color: #5c3d6e;
    text-align: center;
    margin-top: 1rem;
    border: 1.5px solid #f8bbd0;
    animation: fadeSlide 0.4s ease forwards;
}
@keyframes fadeSlide {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Checklist ── */
.check-item {
    display: flex;
    align-items: center;
    gap: 0.8rem;
    padding: 0.8rem 1rem;
    background: var(--blue2);
    border-radius: 12px;
    margin-bottom: 0.6rem;
    font-weight: 600;
    font-size: 1rem;
    border: 1.5px solid #bbdefb;
    transition: all 0.2s;
}
.check-item.done {
    background: #e8f5e9;
    border-color: #a5d6a7;
    text-decoration: line-through;
    color: #388e3c;
}
.progress-bar-wrap {
    background: #f0d9eb;
    border-radius: 99px;
    height: 10px;
    margin: 0.8rem 0;
    overflow: hidden;
}
.progress-bar-fill {
    background: linear-gradient(90deg, #f2a7c3, #90caf9);
    height: 100%;
    border-radius: 99px;
    transition: width 0.4s ease;
}

/* ── Video cards ── */
.video-card {
    background: white;
    border-radius: 16px;
    padding: 1rem 1.2rem;
    border: 1.5px solid var(--border);
    box-shadow: var(--shadow);
    margin-bottom: 1rem;
    transition: all 0.18s;
}
.video-card:hover { border-color: var(--blue); transform: translateY(-2px); }

/* ── Special page ── */
.special-box {
    background: linear-gradient(135deg, #fce4ec, #e3f2fd);
    border-radius: 24px;
    padding: 2.5rem 2rem;
    text-align: center;
    border: 2px dashed #f2a7c3;
    animation: fadeSlide 0.5s ease forwards;
}

/* ── Back button ── */
.back-btn > button {
    background: linear-gradient(135deg, #f8bbd0, #bbdefb) !important;
    border: none !important;
    color: #5c3d6e !important;
    font-weight: 700 !important;
}

/* Telegram badge */
.tg-badge {
    display: inline-block;
    background: #e3f2fd;
    border: 1.5px solid #90caf9;
    border-radius: 99px;
    padding: 0.25rem 0.9rem;
    font-size: 0.82rem;
    font-weight: 700;
    color: #1565c0;
    margin-top: 0.5rem;
}
</style>
"""


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────
def go(page: str):
    st.session_state.page = page
    st.rerun()


def back_button():
    st.markdown("<div class='back-btn'>", unsafe_allow_html=True)
    if st.button("← Back to Dashboard"):
        go("home")
    st.markdown("</div>", unsafe_allow_html=True)


def tg_badge(sent: bool):
    if sent:
        st.markdown("<div class='tg-badge'>✈️ Telegram notified!</div>", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  PAGE: HOME
# ─────────────────────────────────────────────
def page_home():
    # Hero
    now = datetime.datetime.now()
    hour = now.hour
    greeting = "Good morning" if hour < 12 else ("Good afternoon" if hour < 18 else "Good evening")

    st.markdown(f"""
    <div class='hero'>
        <div class='hero-name'>Welcome, Oqilbek 💙</div>
        <div style='font-size:1.5rem;margin:0.3rem 0;'>{greeting}! ✨</div>
        <div class='hero-sub'>
            This site was created specially for you — because you once said
            I couldn't create this type of website. 😄<br>
            Well… here it is. Just for you.
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Nav grid — using real buttons laid out in columns
    st.markdown("<div style='margin-bottom:0.5rem;font-weight:700;font-size:1.05rem;color:var(--sub);text-align:center;'>What would you like to do today?</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class='nav-card'>
            <div class='nav-icon'>🌤️</div>
            <div class='nav-label'>About His Day</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open →", key="nav_day"):
            go("day")

        st.markdown("""
        <div class='nav-card' style='margin-top:1rem;'>
            <div class='nav-icon'>🔔</div>
            <div class='nav-label'>Quick Reminder</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open →", key="nav_remind"):
            go("reminder")

    with col2:
        st.markdown("""
        <div class='nav-card'>
            <div class='nav-icon'>🎬</div>
            <div class='nav-label'>Cartoon Time</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open →", key="nav_cartoon"):
            go("cartoon")

        st.markdown("""
        <div class='nav-card' style='margin-top:1rem;border-color:#f2a7c3;'>
            <div class='nav-icon'>🎁</div>
            <div class='nav-label'>Special Page</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Open →", key="nav_special"):
            go("special")

    # Today's date
    st.markdown(f"""
    <div style='text-align:center;margin-top:1rem;color:var(--sub);font-size:0.88rem;'>
        📅 {now.strftime("%A, %d %B %Y")}
    </div>
    """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  PAGE: ABOUT HIS DAY
# ─────────────────────────────────────────────
DAY_OPTIONS = {
    "🌧️ Heavy":  ("Oqilbek is having a heavy day 🌧️",
                   "That's okay, Oqilbek. Heavy days make you stronger. 💪\nTake it easy tonight — you deserve rest."),
    "😐 Normal": ("Oqilbek is having a normal day 😐",
                   "A normal day is still a good day, Oqilbek! 🌿\nSometimes calm is exactly what we need."),
    "☀️ Good":   ("Oqilbek is having a good day ☀️",
                   "That's amazing, Oqilbek! ☀️ Keep that energy!\nYou are doing great — keep smiling! 😊"),
}


def page_day():
    back_button()
    st.markdown("<div class='sec-title'>🌤️ About Your Day</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>Hey Oqilbek, how was your day today?</div>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    cols = [col1, col2, col3]
    keys = list(DAY_OPTIONS.keys())

    for i, key in enumerate(keys):
        with cols[i]:
            if st.button(key, key=f"day_{i}"):
                st.session_state.day_selected = key
                tg_text, _ = DAY_OPTIONS[key]
                ok = send_message(tg_text)
                st.session_state.day_tg_sent = ok

    if st.session_state.day_selected:
        tg_text, screen_msg = DAY_OPTIONS[st.session_state.day_selected]
        st.markdown(f"<div class='day-response'>{screen_msg}</div>", unsafe_allow_html=True)
        tg_badge(st.session_state.get("day_tg_sent", False))


# ─────────────────────────────────────────────
#  PAGE: CARTOON TIME
# ─────────────────────────────────────────────
CARTOONS = [
    {"title": "Cartoon 1 🐱", "url": "https://www.youtube.com/embed/cK0VLxLb_lg"},
    {"title": "Cartoon 2 🦆", "url": "https://www.youtube.com/embed/uJ2dmylY1Mw"},
    {"title": "Cartoon 3 🐭", "url": "https://www.youtube.com/embed/g6VJUi6KuKY"},
    {"title": "Live Stream 🎥", "url": "https://www.youtube.com/embed/vgRHDhgFOB4"},
]


def page_cartoon():
    back_button()
    st.markdown("<div class='sec-title'>🎬 Cartoon Time</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>Do you want to watch cartoons to relax for 15 minutes? 😊 Pick one below!</div>", unsafe_allow_html=True)

    if "cartoon_idx" not in st.session_state:
        st.session_state.cartoon_idx = None

    cols = st.columns(4)
    for i, c in enumerate(CARTOONS):
        with cols[i]:
            if st.button(c["title"], key=f"cartoon_{i}"):
                st.session_state.cartoon_idx = i
                if not st.session_state.cartoon_sent:
                    ok = send_message("Oqilbek is watching cartoons to relax 🎬")
                    st.session_state.cartoon_sent = ok if ok else True

    if st.session_state.cartoon_idx is not None:
        chosen = CARTOONS[st.session_state.cartoon_idx]
        st.markdown(f"""
        <div class='oq-card' style='margin-top:1rem;'>
            <div style='font-weight:700;font-size:1.1rem;margin-bottom:0.8rem;'>▶️ Now playing: {chosen['title']}</div>
        </div>
        """, unsafe_allow_html=True)
        st.components.v1.iframe(chosen["url"], height=380)
        tg_badge(st.session_state.cartoon_sent)
    else:
        st.markdown("""
        <div class='oq-card' style='text-align:center;padding:2rem;'>
            <div style='font-size:2.5rem;'>🎬</div>
            <div style='color:var(--sub);margin-top:0.5rem;'>Select a cartoon above to start watching!</div>
        </div>
        """, unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  PAGE: QUICK REMINDER
# ─────────────────────────────────────────────
def page_reminder():
    back_button()
    st.markdown("<div class='sec-title'>🔔 Quick Reminder</div>", unsafe_allow_html=True)
    st.markdown("<div class='sec-sub'>A little self-care checklist for you, Oqilbek 💙</div>", unsafe_allow_html=True)

    checklist: dict = st.session_state.checklist
    done_count = sum(checklist.values())
    total = len(checklist)
    pct = int((done_count / total) * 100)

    # Progress bar
    st.markdown(f"""
    <div style='display:flex;justify-content:space-between;font-size:0.88rem;color:var(--sub);margin-bottom:0.3rem;'>
        <span>Progress</span><span>{done_count}/{total} done</span>
    </div>
    <div class='progress-bar-wrap'>
        <div class='progress-bar-fill' style='width:{pct}%;'></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    for item in checklist:
        done = checklist[item]
        cls = "check-item done" if done else "check-item"
        icon = "✅" if done else "⬜"
        st.markdown(f"<div class='{cls}'>{icon} &nbsp; {item}</div>", unsafe_allow_html=True)
        if not done:
            if st.button(f"Mark done", key=f"chk_{item}"):
                st.session_state.checklist[item] = True
                send_message(f"Oqilbek just completed: {item} ✅")
                st.rerun()

    if done_count == total:
        st.markdown("""
        <div class='day-response' style='margin-top:1rem;'>
            🎉 Amazing, Oqilbek! You completed all your self-care tasks today!<br>
            You are taking great care of yourself. Keep it up! 💙
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔄 Reset checklist"):
        for k in st.session_state.checklist:
            st.session_state.checklist[k] = False
        st.rerun()


# ─────────────────────────────────────────────
#  PAGE: SPECIAL PAGE
# ─────────────────────────────────────────────
def page_special():
    back_button()

    if not st.session_state.special_open:
        st.markdown("""
        <div class='oq-card' style='text-align:center;padding:2.5rem;'>
            <div style='font-size:3rem;margin-bottom:0.5rem;'>🎁</div>
            <div class='sec-title'>A Special Page</div>
            <div class='sec-sub'>Are you sure you want to open this? 😏</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Yes, open it! 🎉", key="open_special"):
            st.session_state.special_open = True
            st.rerun()
    else:
        st.markdown("""
        <div class='special-box'>
            <div style='font-size:4rem;'>😄</div>
            <div style='font-family:"Playfair Display",serif;font-size:2rem;color:#5c3d6e;margin:0.5rem 0;'>
                You are idiot 😄
            </div>
            <p style='color:#7a5a8a;font-size:1.05rem;line-height:1.7;margin-top:0.8rem;'>
                Just kidding! 😂<br><br>
                You are actually one of the most curious, motivated, and interesting people.<br>
                The fact that you're exploring this page proves it! 🌟<br><br>
                <strong>This page was made just to make you smile. 😊💙</strong>
            </p>
            <div style='font-size:2rem;margin-top:1rem;'>🎊 🎈 🎉 💙 🎈 🎊</div>
        </div>
        """, unsafe_allow_html=True)

        # Placeholder image — replace URL with a real image if desired
        st.markdown("<br>", unsafe_allow_html=True)
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/thumb/4/47/PNG_transparency_demonstration_1.png/280px-PNG_transparency_demonstration_1.png",
            caption="A little surprise 🎁 (replace this with any image you like!)",
            use_container_width=False,
            width=280,
        )

        if st.button("😄 Close this page"):
            st.session_state.special_open = False
            st.rerun()


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────
def main():
    init_state()
    st.markdown(CSS, unsafe_allow_html=True)

    page = st.session_state.page
    if page == "home":
        page_home()
    elif page == "day":
        page_day()
    elif page == "cartoon":
        page_cartoon()
    elif page == "reminder":
        page_reminder()
    elif page == "special":
        page_special()


if __name__ == "__main__":
    main()
