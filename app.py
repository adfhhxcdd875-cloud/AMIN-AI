import streamlit as st
import google.generativeai as genai

# 1. إعداد الواجهة
st.set_page_config(page_title="AMIN AI", page_icon="🤖", layout="centered")

# 2. رابط صورتك الشخصية
avatar_url = "https://img2.arabsh.com/i/00346/584fom6x05id.jpg"

st.title("🤖 AMIN-AI")
st.write("مرحباً بك في عالم أمين العبيدي للذكاء الاصطناعي")

# 3. الـ API Key الخاص بك (اللي بيبدأ بـ AIza)
API_KEY = "AIzaSyCsGi0fuT3IJFd39PhvvRTs6nDH9OaSteg" # حط المفتاح بتاعك هنا كامل
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل
for message in st.session_state.messages:
    role = message["role"]
    avatar = avatar_url if role == "assistant" else "👤"
    with st.chat_message(role, avatar=avatar):
        st.markdown(message["content"])

# منطقة الشات
if prompt := st.chat_input("اسأل AMIN AI..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar="👤"):
        st.markdown(prompt)

    with st.chat_message("assistant", avatar=avatar_url):
        try:
            response = model.generate_content(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"Error: {e}")
