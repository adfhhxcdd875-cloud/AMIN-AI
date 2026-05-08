import streamlit as st
import google.generativeai as genai

# 1. إعداد الواجهة
st.set_page_config(page_title="AMIN AI", page_icon="🤖", layout="centered")

# 2. رابط صورتك الشخصية
avatar_url = "https://img2.arabsh.com/i/00346/584fom6x05id.jpg"

st.title("🤖 AMIN-AI")
st.write("مرحباً بك في عالم أمين العبيدي للذكاء الاصطناعي")

# 3. إعداد الـ API Key (جرب المفتاح ده)
API_KEY = "AIzaSyCKwvOdVo75kAIK7Fw35eRPiJ0xO_3UsRM"
genai.configure(api_key=API_KEY)

model = genai.GenerativeModel('gemini-1.5-flash')

if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسايل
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
            # محاولة توليد رد
            response = model.generate_content(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error("يا أمين، الـ API Key محتاج يتغير. ادخل على الموقع ده هات مفتاح جديد: https://aistudio.google.com/app/apikey")
            st.info(f"الخطأ التقني: {e}")
