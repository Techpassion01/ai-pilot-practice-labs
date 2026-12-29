"""The complete assistant: answers with sources, feedback, a way to a person, changes with approval, and a log.

Start it with:  streamlit run app.py
"""
import uuid

import streamlit as st
from openai import OpenAIError

import logbook
from assistant import VERSION, cited, find_passages
from changes import Approvals, ask_with_tools
from desk import instructions
from guard import unknown_amounts
from knowledge import open_store
from review import review_page

CUSTOMER, REVIEWER = "Summit Roofing (sample)", "Olivia Hart"
st.set_page_config(page_title="Larkfield rental desk")
st.title("Larkfield rental desk")


@st.cache_resource(show_spinner="Opening the documents ...")
def get_parts():
    logbook.delete_old()
    return open_store(), Approvals()


store, approvals = get_parts()
# A real app needs a real sign-in. This switch only shows the three views of the demo.
view = st.sidebar.radio("Signed in as", [CUSTOMER, REVIEWER, "Log of the assistant"])

if view == REVIEWER:
    review_page(approvals, REVIEWER, after=lambda line: line and logbook.write("approval", **{**line, "reason": logbook.private(line["reason"])}))
    st.stop()
if view == "Log of the assistant":
    lines = logbook.read()
    st.write(f"{len(lines)} lines. Lines older than 30 days are deleted.")
    for line in reversed(lines[-20:]):
        with st.expander(f"{line['time']}  {line['kind']}"):
            st.json(line)
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = []
messages = st.session_state.messages


def answer(question):
    """Search, ask, check, write the log line."""
    messages.append({"role": "user", "content": question})
    try:
        passages = find_passages(store, messages)
        result = ask_with_tools(messages, CUSTOMER, instructions(VERSION, passages))
    except OpenAIError as error:
        logbook.write("error", error=type(error).__name__)
        messages.append({"role": "assistant", "content": "The assistant is not available right now. Please call 555-0142."})
        return
    number = f"{st.session_state.setdefault('talk', uuid.uuid4().hex[:6])}-{len(messages) // 2 + 1}"
    message = {"role": "assistant", "content": result["text"], "number": number, "sources": cited(result["text"], passages)}
    known = " ".join(p["text"] for p in passages)
    if result["proposal"]:                               # the prices of the prepared change are known too
        known += f" ${result['proposal']['old_price']} ${result['proposal']['new_price']}"
    logbook.write("answer", number=number, prompt_version=VERSION, question=logbook.private(question), answer=logbook.private(result["text"]),
                  passages=[p["id"] for p in passages], tools=[step["tool"] for step in result["steps"]],
                  amounts_to_check=unknown_amounts(result["text"], known), input_tokens=result["input_tokens"],
                  output_tokens=result["output_tokens"], seconds=result["seconds"], cost=round(result["cost"], 6))
    if result["proposal"]:
        message["request"] = approvals.add(result["proposal"], question)
    messages.append(message)


def save_vote(number):
    vote = st.session_state[f"vote-{number}"]
    if vote is not None:
        logbook.write("feedback", number=number, vote=["down", "up"][vote])


st.caption("You are writing with an AI assistant. It can be wrong. A person helps you at 555-0142.")
question = st.chat_input("Ask about prices, rules or your reservation", max_chars=500)
if question:
    with st.spinner("One moment ..."):
        answer(question)

for m in messages:
    with st.chat_message(m["role"]):
        st.text(m["content"])                 # plain text: a picture address in it is never loaded
        if m.get("request"):
            st.warning(approvals.status(m["request"]))
        if m.get("sources"):
            with st.expander("Where this comes from"):
                for source in m["sources"]:
                    section = f"section {source['section']}, " if str(source["section"]).isdigit() else ""
                    st.text(f"{source['source']}, {section}{source['heading']}: {source['text']}")
        if m.get("number"):
            st.feedback("thumbs", key=f"vote-{m['number']}", on_change=save_vote, args=[m["number"]])

with st.sidebar.form("handover", clear_on_submit=True):
    st.write("Talk to a person: 555-0142, or")
    contact = st.text_input("Your phone number or email")
    if st.form_submit_button("Ask the desk to call me") and contact:
        # The contact goes to the desk, in its own file. The log only notes that somebody asked.
        asked = next((m["content"] for m in reversed(messages) if m["role"] == "user"), "no question yet")
        with open("call_back.txt", "a", encoding="utf-8") as file:
            file.write(f"{contact} | {asked}\n")
        logbook.write("handover", number=messages[-1].get("number", "") if messages else "")
        st.success("Thank you. The desk will call you.")
