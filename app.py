import streamlit as st
import time
from agents.agent import run_agent
from db import load_memory, save_memory

st.set_page_config(layout="wide")

# ================= UI =================
st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background: linear-gradient(180deg, #E8F5E9, #FAFAF7);
}

.user {
    background: #DCF8C6;
    padding: 12px;
    border-radius: 15px;
    margin: 6px;
    max-width: 70%;
}

.bot {
    background: #F3F1EC;
    padding: 12px;
    border-radius: 15px;
    margin: 6px;
    max-width: 70%;
}
</style>
""", unsafe_allow_html=True)

# ================= STATE =================
if "chat" not in st.session_state:
    st.session_state.chat = []

if "memory" not in st.session_state:
    st.session_state.memory = load_memory()

# ================= SIDEBAR =================
st.sidebar.title("🧠 Memory")

for item in reversed(st.session_state.memory[-15:]):
    st.sidebar.markdown(f"**Q:** {item['q']}")
    st.sidebar.markdown(f"**A:** {item['a']}")
    st.sidebar.markdown("---")

# ================= TITLE =================
st.title("🤖 Smart AI Agent")

# ================= STREAM =================
def stream_text(text):
    placeholder = st.empty()
    full = ""

    for word in text.split():
        full += word + " "
        placeholder.markdown(f"<div class='bot'>🤖 {full}</div>", unsafe_allow_html=True)
        time.sleep(0.02)

# ================= INPUT =================
query = st.chat_input("Ask something...")

if query:
    response = run_agent(query, st.session_state)

    st.session_state.chat.append(("user", query))
    st.session_state.chat.append(("bot", response))

    st.session_state.memory.append({"q": query, "a": response})
    save_memory(st.session_state.memory)

    stream_text(response)

# ================= CHAT =================
for role, msg in reversed(st.session_state.chat[:-1]):
    if role == "user":
        st.markdown(f"<div class='user'>🧑‍💻 {msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot'>🤖 {msg}</div>", unsafe_allow_html=True)