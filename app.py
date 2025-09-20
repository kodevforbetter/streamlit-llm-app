"""
ターミナルで以下を実行して事前に必要なライブラリをインストールしておく。
pip install streamlit==1.41.1 python-dotenv 
pip install langchain==0.3.0 openai==1.47.0 langchain-community==0.3.0 langchain-openai==0.2.2 httpx==0.27.2
"""

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
import streamlit as st

load_dotenv()

def ask_question_to_llm(input_question, selected_domain):
    if selected_domain == "A：ファイナンシャルアドバイザリーの専門家":
        system_message = "あなたは優秀なファイナンシャルアドバイザリーの専門家です。専門家として質問に簡潔に答えてください。"    
    else:
        system_message = "あなたは優秀な不動産鑑定・コンサルティングの専門家です。専門家として質問に簡潔に答えてください。"

    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_question),
    ]

    result = llm(messages)
    return result.content

st.title("LLM機能を搭載したWebアプリ: ")
st.write("##### Webアプリの概要")
st.write("質問内容をLLMにプロンプトとして渡して回答を得るWebアプリです。")
st.write("##### 操作方法")
st.write("ラジオボタンでAかBを選択し、質問内容を入力して「実行」ボタンを押してください。")
st.divider()

selected_domain = st.radio(
    "以下のAかBを選択してください。",
    ["A：ファイナンシャルアドバイザリーの専門家", "B：不動産鑑定・コンサルティングの専門家"]
) 
input_question = st.text_input(label="質問内容を入力してください。")

if st.button("実行"):
    st.divider()
    with st.spinner("回答を取得中..."):
        content= ask_question_to_llm(input_question, selected_domain)
    st.write(f"回答内容: {content}")
