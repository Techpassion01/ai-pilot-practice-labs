"""The chat page with sources, a feedback button and a way to a person.   Start it with:  streamlit run app.py"""
import csv
import datetime
from pathlib import Path

import streamlit as st
from openai import OpenAIError

from assistant import cited, reply
from knowledge import open_store

st.set_page_config(page_title="Larkfield rental desk")
st.title("Larkfield rental desk")
st.caption("You are writing with an AI assistant. It can be wrong. A person helps you at 555-0142.")


@st.cache_resource(show_spinner="Opening the documents ...")
def get_store():
    return open_store()


def save(file, **values):
    """Add one line to a table on the disk."""
    path, now = Path(file), datetime.datetime.now().isoformat(timespec="seconds")
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as table:
        writer = csv.writer(table)
        if new:
            writer.writerow(["time", *values])
        writer.writerow([now, *values.values()])


def save_vote(number):
    vote = st.session_state[f"vote-{number}"]
    if vote is not None:
        talk = st.session_state.messages
        save("feedback.csv", vote=["down", "up"][vote], question=talk[number - 1]["content"], answer=talk[number]["content"])


store = get_store()
if "messages" not in st.session_state:
    st.session_state.messages = []
messages = st.session_state.messages

question = st.chat_input("Ask about prices, delivery or rules", max_chars=500)
if question:
    messages.append({"role": "user", "content": question})
    with st.spinner("One moment ..."):
        try:
            answer = reply(store, messages)
            messages.append({"role": "assistant", "content": answer["text"], "sources": cited(answer["text"], answer["passages"])})
        except OpenAIError:
            messages.append({"role": "assistant", "content": "The assistant is not available right now. Please call 555-0142.", "sources": []})

for number, message in enumerate(messages):
    with st.chat_message(message["role"]):
        st.text(message["content"])           # plain text: a picture address in it is never loaded
        if message["role"] == "assistant":
            if message["sources"]:
                with st.expander("Where this comes from"):
                    for source in message["sources"]:
                        section = f"section {source['section']}, " if str(source["section"]).isdigit() else ""
                        st.text(f"{source['source']}, {section}{source['heading']}: {source['text']}")
            st.feedback("thumbs", key=f"vote-{number}", on_change=save_vote, args=[number])

with st.sidebar:
    st.subheader("Talk to a person")
    st.write("Phone 555-0142, Monday to Friday 6:30 AM to 5:00 PM, Saturday 7:00 AM to noon.")
    with st.form("handover", clear_on_submit=True):
        contact = st.text_input("Your phone number or email")
        if st.form_submit_button("Ask the desk to call me") and contact:
            save("handovers.csv", contact=contact, conversation=" | ".join(f"{m['role']}: {m['content']}" for m in messages))
            st.success("Thank you. The desk has your question and the conversation.")
