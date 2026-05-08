import streamlit as st
import google.generativeai as genai

# إعداد الواجهة
st.set_page_config(page_title="AMIN AI", page_icon="👤")
st.title("👤 AMIN AI")
st.write("مرحباً بك، أنا الذكاء الاصطناعي الخاص بأمين العبيدي")

# حط الـ API Key بتاعك هنا (اللي بيبدأ بـ UsRM)
genai.configure(api_key="AIzaSyCKwvOdVo75kAIK7Fw35eRPiJ0xO_3UsRM")

model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("اسأل AMIN AI..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = model.generate_content(prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
