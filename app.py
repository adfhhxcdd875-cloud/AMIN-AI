import streamlit as st
import google.generativeai as genai

# إعداد الواجهة
st.set_page_config(page_title="AMIN AI", page_icon="🤖")

# رابط صورتك
avatar_url = "https://img2.arabsh.com/i/00346/584fom6x05id.jpg"

st.title("🤖 AMIN-AI")

# تأكد إن المفتاح بتاعك محطوط هنا صح
genai.configure(api_key="AIzaSyDbl6W6ajz0WGopztnP8-nsJKo3-Jgqg-U")

# تغيير الموديل لنسخة مستقرة (Gemini 1.5 Pro) عشان نتفادى خطأ 404
model = genai.GenerativeModel('gemini-1.5-pro')

if "messages" not in st.session_state:
    st.session_state.messages = []

for m in st.session_state.messages:
    with st.chat_message(m["role"], avatar=(avatar_url if m["role"]=="assistant" else "👤")):
        st.markdown(m["content"])

if p := st.chat_input("اسأل AMIN AI..."):
    st.session_state.messages.append({"role": "user", "content": p})
    with st.chat_message("user", avatar="👤"): st.markdown(p)
    with st.chat_message("assistant", avatar=avatar_url):
        try:
            r = model.generate_content(p)
            st.markdown(r.text)
            st.session_state.messages.append({"role": "assistant", "content": r.text})
        except Exception as e:
            st.error(f"حدث خطأ: {e}")
