import streamlit as st
from ask import answer, rewrite

st.title("مساعد المحل")
st.html("<style>.stApp { direction: rtl }</style>")

chat = st.session_state.setdefault("chat", [])
for role, text in chat:
    st.chat_message(role).write(text)

question = st.chat_input("اكتب سؤالك")
if question:
    st.chat_message("user").write(question)
    history = [f"{role}: {text}" for role, text in chat]
    full = rewrite(question, history)
    text, hits = answer(full)
    st.chat_message("assistant").write(text)
    with st.expander("المصادر"):
        for h in hits:
            st.write(h["source"], "|", h["text"])
    chat += [("user", question), ("assistant", text)]
