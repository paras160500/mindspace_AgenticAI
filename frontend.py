# import streamlit as st 
# import requests 

# st.set_page_config(page_title="AI Mental Health" , layout = "wide")
# st.title("Mind Space - AI Mental Health Therapist")

# BACK_END_URL = "http://localhost:8000/ask"

# # Initialise the Chat history
# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []


# # Chat Input 
# user_input = st.chat_input("Whats on you mind today")
# if user_input:
#     # Append User message
#     st.session_state.chat_history.append({"role" : "user" , "content" : user_input})

#     # AI Agent
#     response = requests.post(BACK_END_URL , json = {"message" : user_input})
#     st.session_state.chat_history.append({"role" : "assistant" , "content" : f"{response.json()['response']} \n\nWITH TOOL : [{response.json()['tool_called']}]"})
    


# # Show messages from backend 
# for msg in st.session_state.chat_history:
#     with st.chat_message(msg['role']):
#         st.write(msg['content'])



#################################################################################################################
#################################################################################################################
#################################################################################################################
######################################### AI Generated UI Design ################################################
#################################################################################################################
#################################################################################################################
#################################################################################################################


import streamlit as st
import requests

# 1. Page Configuration (Must be first)
st.set_page_config(
    page_title="MindSpace", 
    layout="centered", 
    page_icon="🌿"
)

# 2. Comprehensive Premium Light UI Stylesheet
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

/* ── Design System Variables (Pure Light Theme) ── */
:root {
    --bg-main:       #fcfbfa;
    --brand-sage:    #3d6346;
    --brand-light:   #5b8c66;
    --brand-bg:      rgba(61, 99, 70, 0.05);
    --text-primary:  #1e1b18;
    --text-muted:    #6e6760;
    --surface-white: #ffffff;
    --border-soft:   rgba(61, 99, 70, 0.12);
    --card-shadow:   0 8px 32px rgba(30, 27, 24, 0.03);
}

/* ── Base App Wrapper Fixes ── */
html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
    background-color: var(--bg-main) !important;
    font-family: 'Plus Jakarta Sans', sans-serif !important;
    color: var(--text-primary) !important;
}

/* Elegant, non-intrusive ambient background glow */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed; inset: 0; z-index: 0; pointer-events: none;
    background: 
        radial-gradient(circle at 10% 10%, rgba(91, 140, 102, 0.12) 0%, transparent 40%),
        radial-gradient(circle at 90% 80%, rgba(232, 180, 162, 0.15) 0%, transparent 50%);
    filter: blur(60px);
}

/* Remove default Streamlit decoration headers/footers */
#MainMenu, footer, header, 
[data-testid="stToolbar"], 
[data-testid="stDecoration"], 
[data-testid="stStatusWidget"] { 
    display: none !important; 
}

/* Center Layout Optimization */
.block-container {
    padding-top: 3rem !important;
    padding-bottom: 7rem !important;
    max-width: 680px !important;
    position: relative; 
    z-index: 1;
}

/* ── Header UI ── */
.app-header {
    text-align: center;
    padding-bottom: 2rem;
}
.app-logo {
    font-size: 2.5rem;
    margin-bottom: 0.2rem;
    display: inline-block;
    filter: drop-shadow(0 4px 12px rgba(61, 99, 70, 0.15));
}
.app-title {
    font-family: 'Cinzel', serif;
    font-size: 2.4rem;
    font-weight: 500;
    letter-spacing: 2px;
    color: var(--brand-sage);
    margin: 0;
}
.app-subtitle {
    font-size: 0.85rem;
    color: var(--text-muted);
    letter-spacing: 0.5px;
    font-weight: 400;
    margin-top: 0.4rem;
}

/* ── Interactive Mood Pill Deck ── */
.mood-deck {
    display: flex;
    justify-content: center;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin: 0rem 0 2.5rem 0;
}
.mood-btn {
    background: var(--surface-white);
    border: 1px solid var(--border-soft);
    border-radius: 100px;
    padding: 0.45rem 1.1rem;
    font-size: 0.8rem;
    font-weight: 500;
    color: var(--text-muted);
    box-shadow: var(--card-shadow);
    transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
    cursor: pointer;
}
.mood-btn:hover {
    border-color: var(--brand-light);
    color: var(--brand-sage);
    background: var(--brand-bg);
    transform: translateY(-2px);
}

/* ── Seamless Equal-Padding Chat Bubbles ── */
[data-testid="stChatMessage"] {
    background-color: transparent !important;
    padding: 0.6rem 0 !important;
}

/* Reset inner layout alignment */
[data-testid="stChatMessage"] [data-testid="stChatMessageContent"] {
    background-color: var(--surface-white) !important;
    border: 1px solid var(--border-soft) !important;
    box-shadow: var(--card-shadow) !important;
    
    /* Perfect Symmetric Padding Core Implementation */
    padding: 1.25rem 1.25rem !important; 
    border-radius: 16px !important;
    
    color: var(--text-primary) !important;
    font-size: 0.92rem !important;
    line-height: 1.6 !important;
    max-width: 85% !important;
}

/* Assistant Bubble Nuances */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stChatMessageContent"] {
    border-top-left-radius: 2px !important;
}
[data-testid="chatAvatarIcon-assistant"] {
    background: linear-gradient(135deg, var(--brand-light), var(--brand-sage)) !important;
    border-radius: 50% !important;
}

/* User Bubble Nuances (Clean Light Highlight Accent) */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) [data-testid="stChatMessageContent"] {
    background-color: var(--brand-bg) !important;
    border-color: rgba(61, 99, 70, 0.18) !important;
    border-radius: 16px !important;
    border-top-right-radius: 2px !important;
}
[data-testid="chatAvatarIcon-user"] {
    background: #e8b4a2 !important;
    border-radius: 50% !important;
}

/* ── Static Welcome Deck Card ── */
.welcome-box {
    background: var(--surface-white);
    border: 1px solid var(--border-soft);
    border-radius: 24px;
    padding: 3rem 2rem;
    text-align: center;
    box-shadow: var(--card-shadow);
    margin-bottom: 2rem;
}
.welcome-title {
    font-family: 'Cinzel', serif;
    font-size: 1.25rem;
    color: var(--brand-sage);
    margin-bottom: 0.6rem;
}
.welcome-text {
    font-size: 0.88rem;
    color: var(--text-muted);
    max-width: 440px;
    margin: 0 auto;
    line-height: 1.5;
}

/* ── Micro Custom Typing Loader ── */
.loader-box {
    display: flex; gap: 0.75rem; align-items: center; padding: 0.5rem 0;
}
.loader-bubble {
    background: var(--surface-white);
    border: 1px solid var(--border-soft);
    padding: 1rem 1.4rem; border-radius: 16px; border-top-left-radius: 2px;
    display: flex; gap: 5px; align-items: center; box-shadow: var(--card-shadow);
}
.loader-dot {
    width: 6px; height: 6px; background: var(--brand-light); border-radius: 50%; opacity: 0.3;
    animation: bounce 1.2s infinite ease-in-out both;
}
.loader-dot:nth-child(2) { animation-delay: 0.15s; }
.loader-dot:nth-child(3) { animation-delay: 0.3s; }
@keyframes bounce {
    0%, 80%, 100% { transform: scale(0.6); opacity: 0.3; }
    40% { transform: scale(1.1); opacity: 1; }
}

/* ── Utility Integration Badges ── */
.badge-node {
    display: inline-flex; align-items: center; margin-top: 0.5rem;
    background: #f0edf5; border: 1px solid #dcd6e8; border-radius: 4px;
    padding: 0.15rem 0.5rem; font-size: 0.7rem; color: var(--text-muted); font-weight: 500;
}

/* ── System Bottom Input Anchor Box Styling ── */
[data-testid="stBottom"] {
    background-color: transparent !important;
    border: none !important;
}
[data-testid="stBottom"] > div {
    background: linear-gradient(180deg, transparent 0%, var(--bg-main) 25%) !important;
    padding-bottom: 2.5rem !important;
}

/* ── AIRTIGHT LOCK: Nuclear Input Field CSS Customization ── */
[data-testid="stChatInput"] {
    background-color: #ffffff !important;
    background: #ffffff !important;
    border: 1px solid var(--brand-light) !important;
    border-radius: 16px !important;
    box-shadow: 0 12px 30px rgba(30, 27, 24, 0.06) !important;
    padding: 0.25rem 0.5rem !important;
}
[data-testid="stChatInput"]:focus-within {
    border-color: var(--brand-sage) !important;
    box-shadow: 0 12px 35px rgba(61, 99, 70, 0.15) !important;
}

/* Target internal shadowDOM wrappers directly to crush black box bugs */
[data-testid="stChatInput"] > div, 
[data-testid="stChatInput"] > div > div, 
[data-testid="stChatInput"] div {
    background-color: #ffffff !important;
    background: #ffffff !important;
}

/* Force dark readable text on absolute white base canvas */
[data-testid="stChatInput"] textarea {
    background-color: #ffffff !important;
    background: #ffffff !important;
    color: #1e1b18 !important;                  /* Deep Charcoal Text */
    -webkit-text-fill-color: #1e1b18 !important; /* Webkit Engine Patch */
    caret-color: var(--brand-sage) !important;   /* Green blinking cursor */
    font-size: 0.92rem !important;
    opacity: 1 !important;
}
[data-testid="stChatInput"] textarea::placeholder {
    color: #a09890 !important;
    -webkit-text-fill-color: #a09890 !important;
}

/* Input Action Submit Button */
[data-testid="stChatInput"] button {
    background-color: var(--brand-sage) !important;
    border-radius: 10px !important;
}
[data-testid="stChatInput"] button:hover {
    background-color: var(--brand-light) !important;
}
</style>

<div class="app-header">
    <div class="app-logo">🌿</div>
    <h1 class="app-title">MindSpace</h1>
    <div class="app-subtitle">A quiet harbor for your thoughts • Completely anonymous</div>
</div>

<div class="mood-deck">
    <div class="mood-btn">😔 Feeling low</div>
    <div class="mood-btn">😰 Anxious</div>
    <div class="mood-btn">😤 Stressed</div>
    <div class="mood-btn">🌀 Overwhelmed</div>
    <div class="mood-btn">😴 Exhausted</div>
    <div class="mood-btn">🙂 Just checking in</div>
</div>
""", unsafe_allow_html=True)

# 3. Dynamic Runtime DOM Synchronization Engine (Ensures text input never glitches out)
st.markdown("""
<script>
(function(){
    function lockCanvasInput(){
        document.querySelectorAll('[data-testid="stChatInput"] textarea').forEach(function(area){
            area.style.setProperty('background-color','#ffffff','important');
            area.style.setProperty('background','#ffffff','important');
            area.style.setProperty('color','#1e1b18','important');
            area.style.setProperty('-webkit-text-fill-color','#1e1b18','important');
            area.style.setProperty('caret-color','#3d6346','important');
        });
        document.querySelectorAll('[data-testid="stChatInput"] > div, [data-testid="stChatInput"] > div > div').forEach(function(wrap){
            wrap.style.setProperty('background','#ffffff','important');
            wrap.style.setProperty('background-color','#ffffff','important');
        });
    }
    lockCanvasInput();
    new MutationObserver(lockCanvasInput).observe(document.body, {childList:true, subtree:true});
})();
</script>
""", unsafe_allow_html=True)

# ── Controller Architecture Context & Variables ───────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "thinking" not in st.session_state:
    st.session_state.thinking = False

BACKEND = "http://localhost:8000/ask"

# ── Dynamic Initial Welcoming Panel ──
if not st.session_state.messages and not st.session_state.thinking:
    st.markdown("""
    <div class="welcome-box">
        <div class="welcome-title">Take a deep breath</div>
        <div class="welcome-text">There are no expectations or judgments here. Share anything on your mind, or click a mood pill above to start a conversation.</div>
    </div>""", unsafe_allow_html=True)

# ── Streamlit Core Native Feed Generation ──
for msg in st.session_state.messages:
    role = msg["role"]
    content = msg["content"]
    tool = msg.get("tool_called", "")

    with st.chat_message(role, avatar="🌿" if role == "assistant" else "🧑"):
        st.markdown(content)
        if tool:
            st.markdown(f'<div class="badge-node">🛠️ System Node: {tool}</div>', unsafe_allow_html=True)

# ── Polished Processing State Frame ──
if st.session_state.thinking:
    st.markdown("""
    <div class="loader-box">
        <div class="loader-bubble">
            <div class="loader-dot"></div>
            <div class="loader-dot"></div>
            <div class="loader-dot"></div>
        </div>
    </div>""", unsafe_allow_html=True)

# ── Primary Input Handler ──
prompt = st.chat_input("What's on your mind today?")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.thinking = True
    st.rerun()

# ── Background Postback Connection Pipeline ──
if (st.session_state.messages 
        and st.session_state.messages[-1]["role"] == "user" 
        and st.session_state.thinking):
    try:
        r = requests.post(BACKEND, json={"message": st.session_state.messages[-1]["content"]}, timeout=30)
        d = r.json()
        reply = {
            "role": "assistant", 
            "content": d.get("response", "I am here listening closely. 🌿"), 
            "tool_called": d.get("tool_called", "")
        }
    except Exception:
        reply = {
            "role": "assistant", 
            "content": "I encountered a minor issue connection. Let's try that one more time. 🌿", 
            "tool_called": ""
        }
    
    st.session_state.thinking = False
    st.session_state.messages.append(reply)
    st.rerun()