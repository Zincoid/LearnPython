import json
import os

import streamlit as st
from openai import OpenAI
from datetime import datetime


def generate_session_id():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def save_session():
    session_data = {
        "id": st.session_state.current,
        "prompt": st.session_state.prompt,
        "history": st.session_state.history
    }
    os.makedirs("session", exist_ok=True)
    with open(f"session/{session_data['id']}.json", "w", encoding="utf-8") as f:
        json.dump(session_data, f, indent=2, ensure_ascii=False)

def load_sessions() -> list[str]:
    session_list = []
    os.makedirs("session", exist_ok=True)
    for filename in os.listdir("session"):
        if filename.endswith(".json"):
            session_list.append(filename[:-5])
    session_list.sort(reverse=True)
    return session_list

def load_session(session_id):
    try:
        with open(f"session/{session_id}.json", "r", encoding="utf-8") as f:
            session_data = json.load(f)
            st.session_state.current = session_data["id"]
            st.session_state.prompt = session_data["prompt"]
            st.session_state.history = session_data["history"]
    except Exception:
        st.error("加载会话失败", icon="⚠️")

def delete_session(session_id):
    try:
        os.remove(f"session/{session_id}.json")
        if st.session_state.current == session_id:
            st.session_state.current = generate_session_id()
            st.session_state.prompt = "你是一个助手"
            st.session_state.history = []
    except Exception:
        st.error("删除会话失败", icon="⚠️")


client = OpenAI(
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com"
)

if "current" not in st.session_state:
    st.session_state.current = generate_session_id()
if "prompt" not in st.session_state:
    st.session_state.prompt = "你是一个助手"
if "history" not in st.session_state:
    st.session_state.history = []

# 页面 & 标题 & LOGO
st.set_page_config(
    page_title="AI 聊天",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={}
)
st.title("AI 聊天")
st.text(f"会话: {st.session_state.current}")
st.logo("resource/logo.jpg")
st.divider()

# 侧栏
with st.sidebar:
    st.subheader("AI 会话")
    if st.button("新建会话", width="stretch"):
        if st.session_state.history:
            st.session_state.current = generate_session_id()
            st.session_state.prompt = "你是一个助手"
            st.session_state.history = []
            save_session()
            st.rerun()

    st.text("会话历史")
    for session_id in load_sessions():
        col_1, col_2 = st.columns([0.8, 0.2])
        with col_1:
            if st.button(session_id, icon="💾", width="stretch", key=f"load_{session_id}",
                         type= "primary" if st.session_state.current == session_id else "secondary"):
                load_session(session_id)
                st.rerun()
        with col_2:
            if st.button("", icon="❌️", width="stretch", key=f"delete_{session_id}"):
                delete_session(session_id)
                st.rerun()

    st.divider()

    st.subheader("AI 设置")
    prompt = st.text_input("系统提示词:", placeholder="请输入...", value=st.session_state.prompt)
    if prompt:
        st.session_state.prompt = prompt
        save_session()

for message in st.session_state.history:
    st.chat_message(message["role"]).write(message["content"])

user_input = st.chat_input("输入内容以进行聊天...")

if user_input:
    st.chat_message("user").write(user_input)
    st.session_state.history.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": prompt},
            *st.session_state.history
        ],
        stream=True
    )
    # st.chat_message("assistant").write(response.choices[0].message.content)
    # st.session_state.history.append({"role": "assistant", "content": response.choices[0].message.content})
    with st.spinner("AI思考中..."):
        full_response = st.chat_message("assistant").write_stream(response)
        st.session_state.history.append({"role": "assistant", "content": full_response})

    save_session()
    st.rerun()
