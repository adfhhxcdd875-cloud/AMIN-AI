import streamlit as st
import google.generativeai as genai

# 1. إعداد الواجهة والأيقونة
st.set_page_config(page_title="AMIN AI", page_icon="🤖", layout="centered")

# 2. رابط صورتك الشخصية (تم تحديثه)
avatar_url = "https://img2.arabsh.com/i/00346/584fom6x05id.jpg"

st.title("🤖 AMIN-AI")
st.write("مرحباً بك في عالم أمين العبيدي للذكاء الاصطناعي")

# إعداد الـ API Key
genai.configure(api_key="AIzaSyCKwvOdVo75kAIK7Fw35eRPiJ0xO_3UsRM")
model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. عرض الرسايل بالصور الجديدة
for message in st.session_state.messages:
    role = message["role"]
    avatar = avatar_url if role == "assistant" else "👤"
    with st.chat_message(role, avatar=avatar):
        st.markdown(message["content"])

if prompt := st.chat_input("اسأل AMIN AI..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar=avatar_url):
        response = model.generate_content(prompt)
        st.markdown(response.text)
        st.session_state.messages.append({"role": "assistant", "content": response.text})
