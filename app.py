# app.py
import streamlit as st
from rag_chain import ask

st.set_page_config(page_title="GreenWear Support", page_icon="Leaf")

st.title("GreenWear - Support Client IA")
st.caption("Pose-moi ta question, je t’aide avec plaisir !")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ex: Livraison en Belgique ?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Je cherche..."):
            response = ask(prompt)
        st.markdown(response)
        st.session_state.messages.append({"role": "assistant", "content": response})