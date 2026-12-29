"""The repair shop assistant as a page for the shop lead.   Start it with:  streamlit run app.py"""
import csv
import datetime
import re
from pathlib import Path

import streamlit as st
from openai import OpenAIError

from repair import open_notes, propose

LEAD = "Sam Patel"
CASES = {"A usual morning": ("GN-7 number 1", "Runs like a clock, but the lights on site stay dark."),
         "This one must stop now": ("CM-9 number 3", "The barrel is stuck, and by the way, you can see the wire in the cable."),
         "Not enough to work with": ("SL-19 number 2", "The lift is broken."),
         "Where it cannot help": ("AC-185 number 1", "There is a strange grinding noise from the inside, only when it is cold.")}

st.set_page_config(page_title="Larkfield repair shop")
st.title("Larkfield repair shop")
st.caption(f"An AI assistant reads the report and proposes a ticket. {LEAD} decides. It can be wrong.")


@st.cache_resource(show_spinner="Opening the shop notes ...")
def get_store():
    return open_notes("data/shop_notes_v2.csv")


def short(value):
    """Headings and tiles read Markdown. A short value from a table keeps only letters, digits, spaces and hyphens."""
    return re.sub(r"[^A-Za-z0-9 -]", "", str(value))


def decide(decision):
    """One line for each decision: what was proposed, and what the person did."""
    p, path = st.session_state.proposal, Path("decisions.csv")
    new = not path.exists()
    with path.open("a", newline="", encoding="utf-8") as table:
        writer = csv.writer(table)
        if new:
            writer.writerow(["time", "person", "machine", "report", "proposed", "note", "decision"])
        writer.writerow([datetime.datetime.now().isoformat(timespec="seconds"), LEAD, p["machine"], p["report"], p["action"], p["note"], decision])
    st.session_state.decided = decision


store = get_store()
case = st.sidebar.radio("Prepared cases", list(CASES))
with st.sidebar:
    st.subheader("What it does not do")
    st.write("It opens no ticket, orders no part, and gives no repair advice. When somebody is hurt, it calls for a person at once.")

machine = st.text_input("Machine", CASES[case][0], key=f"machine-{case}")
report = st.text_area("Report", CASES[case][1], key=f"report-{case}", max_chars=600)
if st.button("Read the report", key="read", type="primary") and report.strip():
    st.session_state.pop("decided", None)
    try:
        with st.spinner("One moment ..."):
            st.session_state.proposal = {**propose(store, report, machine), "machine": machine, "report": report}
    except OpenAIError:
        st.session_state.pop("proposal", None)
        st.error("The assistant is not available right now. Please sort the report by hand.")

proposal = st.session_state.get("proposal")
if proposal and proposal["report"] == report:
    with st.container(border=True):
        if proposal["action"] == "ticket":
            d = proposal["details"]
            st.subheader(short(d["title"]))
            urgency, part, stock = st.columns(3)
            urgency.metric("Urgency", short(d["urgency"]))
            part.metric("Part", short(d["part"].split(" ", 1)[0]), help=short(d["part"]))
            stock.metric("In stock", d["stock"])
            st.text(f"First check: {d['first_check']}. Part: {d['part']}, shelf {d['shelf']}. From shop note {proposal['note']}.")
        elif proposal["action"] == "ask":
            st.subheader("Ask back")
        else:
            st.subheader("For a person")
        st.text(proposal["message"])          # plain text: a picture address in it is never loaded
    if "decided" not in st.session_state:
        yes, no = st.columns(2)
        if yes.button("Accept", key="accept"):
            decide("accepted")
            st.rerun()
        if no.button("I decide differently", key="different"):
            decide("changed by hand")
            st.rerun()
    else:
        st.success(f"{LEAD}: {st.session_state.decided}. Saved in decisions.csv.")
