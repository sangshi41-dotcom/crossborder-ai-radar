import os
import datetime
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(page_title="CrossBorder AI Radar", layout="centered")

# --- 访问口令保护 ---
APP_PASSWORD = os.getenv("APP_PASSWORD")

if APP_PASSWORD:
    if "authenticated" not in st.session_state:
        st.session_state.authenticated = False

    if not st.session_state.authenticated:
        st.title("CrossBorder AI Radar")
        st.info("该应用已开启访问保护，请输入口令解锁。")
        pwd = st.text_input("访问口令", type="password", placeholder="请输入密码...")
        if st.button("解锁进入", type="primary"):
            if pwd == APP_PASSWORD:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("口令错误，请重试。")
        st.stop()

# --- 主界面 ---
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

st.title("CrossBorder AI Radar")
st.caption("粘贴任意跨境电商或 AI 行业资讯，一键生成中・英・日三语结构化简报")

raw_text = st.text_area("输入新闻/行业文本", height=200, placeholder="在这里粘贴英文、日文或中文的资讯内容...")

if st.button("生成三语情报简报", type="primary"):
    if not raw_text.strip():
        st.warning("请先输入或粘贴一段文本。")
    else:
        with st.spinner("正在分析并生成简报..."):
            prompt = f"""
你是一位跨境电商与 AI 行业分析助手。请阅读以下文本，用极简、克制、客观的风格输出：
1. **核心摘要（中文）**：2-3 句话讲清发生了什么、为什么重要。
2. **Executive Summary (English)**：2-3 concise sentences.
3. **要点まとめ（日本語）**：2-3文で簡潔に。
4. **跨境/AI 业务启发**：列出 2 条最具体的观察或行动建议（中文）。

原文如下：
{raw_text}
"""
            response = client.models.generate_content(
                model="gemini-helium",
                contents=prompt,
            )
            st.session_state.last_report = response.text

# --- 展示结果与导出按钮 ---
if "last_report" in st.session_state:
    st.markdown(st.session_state.last_report)
    st.divider()
    filename = f"radar_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M')}.md"
    st.download_button(
        label="一键导出 Markdown 报告",
        data=st.session_state.last_report,
        file_name=filename,
        mime="text/markdown",
    )
