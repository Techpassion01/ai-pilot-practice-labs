"""The rental desk assistant as a chat page.   Start it with:  streamlit run app.py"""
import streamlit as st
from openai import OpenAIError

from assistant import reply
from knowledge import open_store

st.set_page_config(page_title="Larkfield rental desk")
st.title("Larkfield rental desk")
st.caption("You are writing with an AI assistant. It can be wrong. A person helps you at 555-0142.")


@st.cache_resource(show_spinner="Opening the documents ...")
def get_store():                              # runs once, not at every click
    return open_store()


store = get_store()
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:     # the page is drawn again at every click
    with st.chat_message(message["role"]):
        st.text(message["content"])           # plain text: a picture address in it is never loaded

question = st.chat_input("Ask about prices, delivery or rules", max_chars=500)
if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.text(question)
    with st.chat_message("assistant"), st.spinner("One moment ..."):
        try:
            text = reply(store, st.session_state.messages)["text"]
        except OpenAIError:
            text = "The assistant is not available right now. Please call the rental desk at 555-0142."
        st.text(text)
    st.session_state.messages.append({"role": "assistant", "content": text})
