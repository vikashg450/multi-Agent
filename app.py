# pyrefly: ignore [missing-import]
import streamlit as st
import re
import time
# pyrefly: ignore [missing-import]
from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ResearchMind · Multi-Agent AI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@500;700;800&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

:root {
    --bg: #07090e;
    --card: rgba(15, 20, 30, 0.72);
    --border: rgba(255, 255, 255, 0.08);
    --accent: #ff7b29;
    --accent-2: #ffb347;
    --success: #34d399;
    --text: #eef1f6;
    --muted: #8b95a5;
}

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
    color: var(--text);
}

.stApp {
    background-color: var(--bg);
    background-image:
        radial-gradient(circle at 12% 8%, rgba(255, 123, 41, 0.14), transparent 36%),
        radial-gradient(circle at 88% 85%, rgba(52, 211, 153, 0.09), transparent 38%),
        linear-gradient(rgba(255,255,255,0.025) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,0.025) 1px, transparent 1px);
    background-size: 100% 100%, 100% 100%, 42px 42px, 42px 42px;
}

#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 2rem 2.5rem 4rem;
    max-width: 1220px;
}

/* ── Hero ── */
.hero {
    text-align: center;
    padding: 2.5rem 0 1.8rem;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--accent-2);
    background: rgba(255, 123, 41, 0.1);
    border: 1px solid rgba(255, 123, 41, 0.28);
    padding: 0.35rem 0.9rem;
    border-radius: 999px;
    margin-bottom: 1.1rem;
}
.pulse-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: var(--accent);
    box-shadow: 0 0 10px var(--accent);
    animation: pulse 1.8s infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: 0.4; transform: scale(0.8); }
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.8rem, 6vw, 4.8rem);
    font-weight: 800;
    letter-spacing: -0.04em;
    line-height: 1.02;
    margin: 0;
    background: linear-gradient(120deg, #ffffff 30%, #ff9d5c 70%, #ffb347 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    font-size: 1.02rem;
    color: var(--muted);
    max-width: 580px;
    margin: 1rem auto 0;
    line-height: 1.65;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255, 123, 41, 0.35), transparent);
    margin: 1.8rem 0;
}

/* ── Glass Cards ── */
.glass-card {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 1.6rem 1.8rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 12px 35px rgba(0, 0, 0, 0.35);
    margin-bottom: 1rem;
}

/* ── Input ── */
.stTextInput > label {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.72rem !important;
    letter-spacing: 0.14em !important;
    text-transform: uppercase !important;
    color: var(--accent-2) !important;
}
.stTextInput > div > div > input {
    background: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 12px !important;
    color: #fff !important;
    font-size: 1rem !important;
    padding: 0.8rem 1rem !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 3px rgba(255, 123, 41, 0.18) !important;
}

/* ── Buttons ── */
.stButton > button {
    border-radius: 12px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    transition: all 0.2s ease !important;
}
button[kind="primary"] {
    background: linear-gradient(135deg, #ff7b29 0%, #ff5400 100%) !important;
    color: #090b10 !important;
    border: none !important;
    padding: 0.72rem 1.5rem !important;
    box-shadow: 0 6px 24px rgba(255, 100, 20, 0.32) !important;
}
button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 30px rgba(255, 100, 20, 0.45) !important;
}
button[kind="secondary"] {
    background: rgba(255, 255, 255, 0.04) !important;
    color: #cbd5e1 !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 0.82rem !important;
}
button[kind="secondary"]:hover {
    border-color: rgba(255, 123, 41, 0.45) !important;
    color: #fff !important;
}

/* ── Step Cards ── */
.step-card {
    background: rgba(255, 255, 255, 0.03);
    border: 1px solid rgba(255, 255, 255, 0.07);
    border-radius: 14px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
    position: relative;
    overflow: hidden;
    transition: all 0.25s ease;
}
.step-card.running {
    border-color: rgba(255, 123, 41, 0.55);
    background: rgba(255, 123, 41, 0.07);
    box-shadow: 0 0 22px rgba(255, 123, 41, 0.12);
}
.step-card.done {
    border-color: rgba(52, 211, 153, 0.38);
    background: rgba(52, 211, 153, 0.05);
}
.step-card::before {
    content: "";
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 4px;
    background: rgba(255,255,255,0.08);
}
.step-card.running::before { background: var(--accent); }
.step-card.done::before { background: var(--success); }

.step-row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
}
.step-num {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: var(--accent-2);
    background: rgba(255, 123, 41, 0.12);
    padding: 0.2rem 0.5rem;
    border-radius: 6px;
}
.step-title {
    font-family: 'Syne', sans-serif;
    font-weight: 700;
    font-size: 0.96rem;
    color: #f8fafc;
}
.step-desc {
    font-size: 0.8rem;
    color: var(--muted);
    margin-top: 0.25rem;
    padding-left: 2.6rem;
}
.step-badge {
    margin-left: auto;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.68rem;
    letter-spacing: 0.08em;
}
.badge-waiting { color: #64748b; }
.badge-running { color: var(--accent); }
.badge-done { color: var(--success); }

/* ── Metric / Score Pill ── */
.score-box {
    display: inline-flex;
    align-items: baseline;
    gap: 0.4rem;
    background: rgba(52, 211, 153, 0.1);
    border: 1px solid rgba(52, 211, 153, 0.35);
    padding: 0.65rem 1.2rem;
    border-radius: 14px;
    margin-bottom: 1rem;
}
.score-val {
    font-family: 'Syne', sans-serif;
    font-size: 2rem;
    font-weight: 800;
    color: var(--success);
}
.score-lbl {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    color: #a7f3d0;
    text-transform: uppercase;
}

.section-title {
    font-family: 'Syne', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    color: #f8fafc;
    margin-bottom: 0.9rem;
}

.footer-note {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.7rem;
    color: #64748b;
    text-align: center;
    margin-top: 3.5rem;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)


# ── Helpers ──────────────────────────────────────────────────────────────────
def extract_score(feedback: str) -> str:
    match = re.search(r"(\d+(?:\.\d+)?)\s*/\s*10", feedback)
    return f"{match.group(1)}/10" if match else "N/A"


def step_card(num: str, title: str, state: str, desc: str):
    label_map = {
        "waiting": ("QUEUED", "badge-waiting"),
        "running": ("● ACTIVE", "badge-running"),
        "done": ("✓ COMPLETE", "badge-done"),
    }
    label, cls = label_map.get(state, ("QUEUED", "badge-waiting"))
    card_cls = state if state in ("running", "done") else ""
    st.markdown(f"""
    <div class="step-card {card_cls}">
        <div class="step-row">
            <span class="step-num">{num}</span>
            <span class="step-title">{title}</span>
            <span class="step-badge {cls}">{label}</span>
        </div>
        <div class="step-desc">{desc}</div>
    </div>
    """, unsafe_allow_html=True)


def start_pipeline(selected_topic: str):
    st.session_state.topic_active = selected_topic.strip()
    st.session_state.results = {}
    st.session_state.running = True
    st.session_state.done = False
    st.session_state.start_time = time.time()
    st.session_state.elapsed = None


# ── Session State ────────────────────────────────────────────────────────────
defaults = {
    "results": {},
    "running": False,
    "done": False,
    "topic_active": "",
    "start_time": None,
    "elapsed": None,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge"><span class="pulse-dot"></span> Autonomous Multi-Agent Research</div>
    <h1>ResearchMind</h1>
    <p class="hero-sub">
        Four specialized AI agents search the web, extract deep insights, draft structured reports,
        and critically evaluate the final output in real time.
    </p>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ── Main Workspace ───────────────────────────────────────────────────────────
col_left, col_gap, col_right = st.columns([5.2, 0.4, 4.4])

with col_left:
    st.markdown('<div class="section-title">🎯 Research Brief</div>', unsafe_allow_html=True)
    topic_input = st.text_input(
        "Enter Topic",
        value=st.session_state.topic_active,
        placeholder="e.g. Latest breakthroughs in AI Agents 2026",
        label_visibility="collapsed",
    )

    run_btn = st.button("⚡ Launch Research Pipeline", type="primary", use_container_width=True)

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)
    st.caption("Quick launch examples:")
    ex_cols = st.columns(3)
    examples = [
        "AI Agents in 2026",
        "Fusion energy progress",
        "CRISPR breakthroughs",
    ]
    for idx, ex in enumerate(examples):
        if ex_cols[idx].button(ex, key=f"ex_{idx}", type="secondary", use_container_width=True):
            start_pipeline(ex)
            st.rerun()

    if st.session_state.running or st.session_state.done:
        completed = len(st.session_state.results)
        st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)
        st.progress(completed / 4, text=f"Pipeline progress: {completed}/4 agents completed")
        if st.session_state.elapsed is not None:
            st.caption(f"Completed in {st.session_state.elapsed:.1f}s · Topic: **{st.session_state.topic_active}**")

with col_right:
    st.markdown('<div class="section-title">⚙️ Agent Pipeline</div>', unsafe_allow_html=True)

    r = st.session_state.results
    steps = ["search", "reader", "writer", "critic"]

    def get_step_state(step_key: str) -> str:
        if step_key in r:
            return "done"
        if st.session_state.running:
            for s in steps:
                if s not in r:
                    return "running" if s == step_key else "waiting"
        return "waiting"

    step_card("01", "Search Agent", get_step_state("search"), "Queries Tavily for fresh, reliable web sources")
    step_card("02", "Reader Agent", get_step_state("reader"), "Scrapes the top URL for full article context")
    step_card("03", "Writer Chain", get_step_state("writer"), "Synthesizes findings into a structured report")
    step_card("04", "Critic Chain", get_step_state("critic"), "Audits quality, strengths & assigns a score")


# ── Trigger Pipeline ─────────────────────────────────────────────────────────
if run_btn:
    if not topic_input.strip():
        st.warning("Please enter a research topic first.")
    else:
        start_pipeline(topic_input)
        st.rerun()

if st.session_state.running and not st.session_state.done:
    topic_val = st.session_state.topic_active

    try:
        if "search" not in st.session_state.results:
            with st.spinner("🔍 Search Agent is gathering web intelligence..."):
                search_agent = build_search_agent()
                sr = search_agent.invoke({
                    "messages": [("user", f"Find recent, reliable and detailed information about: {topic_val}")]
                })
                st.session_state.results["search"] = sr["messages"][-1].text
            st.rerun()

        elif "reader" not in st.session_state.results:
            with st.spinner("📄 Reader Agent is scraping the top source..."):
                reader_agent = build_reader_agent()
                rr = reader_agent.invoke({
                    "messages": [(
                        "user",
                        f"Based on the following search results about '{topic_val}', "
                        f"pick the most relevant URL and scrape it for deeper content.\n\n"
                        f"Search Results:\n{st.session_state.results['search']}"
                    )]
                })
                st.session_state.results["reader"] = rr["messages"][-1].text
            st.rerun()

        elif "writer" not in st.session_state.results:
            with st.spinner("✍️ Writer Chain is drafting your report..."):
                research_combined = (
                    f"SEARCH RESULTS:\n{st.session_state.results['search']}\n\n"
                    f"DETAILED SCRAPED CONTENT:\n{st.session_state.results['reader']}"
                )
                st.session_state.results["writer"] = writer_chain.invoke({
                    "topic": topic_val,
                    "research": research_combined,
                })
            st.rerun()

        elif "critic" not in st.session_state.results:
            with st.spinner("🧐 Critic Chain is reviewing the report..."):
                st.session_state.results["critic"] = critic_chain.invoke({
                    "report": st.session_state.results["writer"]
                })
            st.session_state.running = False
            st.session_state.done = True
            if st.session_state.start_time:
                st.session_state.elapsed = time.time() - st.session_state.start_time
            st.rerun()

    except Exception as e:
        st.session_state.running = False
        st.error(f"Pipeline error: {e}")


# ── Results Tabs ─────────────────────────────────────────────────────────────
r = st.session_state.results
if r:
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 Research Output</div>', unsafe_allow_html=True)

    tab_report, tab_critic, tab_raw = st.tabs([
        "📝 Final Report",
        "🧐 Critic Review",
        "🗂️ Raw Agent Logs",
    ])

    with tab_report:
        if "writer" in r:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown(r["writer"])
            st.markdown('</div>', unsafe_allow_html=True)
            st.download_button(
                label="⬇ Download Report (.md)",
                data=r["writer"],
                file_name=f"researchmind_{int(time.time())}.md",
                mime="text/markdown",
                type="primary",
            )
        else:
            st.info("Report will appear here once the Writer Chain finishes.")

    with tab_critic:
        if "critic" in r:
            score = extract_score(r["critic"])
            st.markdown(f"""
            <div class="score-box">
                <span class="score-val">{score}</span>
                <span class="score-lbl">Critic Quality Score</span>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown(r["critic"])
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.info("Critic feedback will appear here once the review completes.")

    with tab_raw:
        if "search" in r:
            with st.expander("🔍 Step 1 · Search Agent Output", expanded=False):
                st.markdown(r["search"])
        if "reader" in r:
            with st.expander("📄 Step 2 · Reader Agent Output", expanded=False):
                st.markdown(r["reader"])


# ── Footer ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer-note">
    RESEARCHMIND · LANGCHAIN MULTI-AGENT ARCHITECTURE · POWERED BY GEMINI & TAVILY
</div>
""", unsafe_allow_html=True)