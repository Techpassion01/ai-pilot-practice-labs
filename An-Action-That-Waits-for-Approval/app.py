"""A change that waits for a person.   Start it with:  streamlit run app.py"""
import streamlit as st
from openai import OpenAIError

from changes import Approvals, ask_with_tools
from review import review_page

CUSTOMER, REVIEWER = "Summit Roofing (sample)", "Olivia Hart"
st.set_page_config(page_title="Larkfield rental desk")
st.title("Larkfield rental desk")


@st.cache_resource
def get_approvals():                          # one list for everybody who opens the page
    return Approvals()


approvals = get_approvals()
# A real app needs a real sign-in. This switch only shows the two sides of the demo.
view = st.sidebar.radio("Signed in as", [CUSTOMER, REVIEWER])

if view == REVIEWER:
    review_page(approvals, REVIEWER)
    st.stop()

st.caption("You are writing with an AI assistant. It prepares changes. A person at the desk decides.")
if "messages" not in st.session_state:
    st.session_state.messages = []
messages = st.session_state.messages

message = st.chat_input("For example: keep the lift from R-4107 until Saturday", max_chars=500)
if message:
    messages.append({"role": "user", "content": message})
    with st.spinner("One moment ..."):
        try:
            answer = ask_with_tools(messages, CUSTOMER)
        except OpenAIError:
            answer = {"text": "The assistant is not available right now. Please call 555-0142.", "proposal": None}
    messages.append({"role": "assistant", "content": answer["text"]})
    if answer["proposal"]:
        messages[-1]["request"] = approvals.add(answer["proposal"], message)

for m in messages:
    with st.chat_message(m["role"]):
        st.text(m["content"])                 # plain text: a picture address in it is never loaded
        if "request" in m:
            st.warning(approvals.status(m["request"]))
