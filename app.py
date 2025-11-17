import streamlit as st
import pandas as pd

df = pd.read_csv("questions.csv")

st.title("Chatbox tra cứu câu hỏi trắc nghiệm")

keyword = st.text_input("Nhập từ khóa để tìm câu hỏi:")

if keyword:
    results = df[df['question'].str.contains(keyword, case=False, na=False)]
    if not results.empty:
        for idx, row in results.iterrows():
            st.write(f"**Câu hỏi:** {row['question']}")
            st.write(f"**Đáp án:** {row['answer']}")
            st.write("---")
    else:
        st.write("Không tìm thấy câu hỏi nào chứa từ khóa.")
