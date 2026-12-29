"""The page of the person who decides."""
from datetime import date

import streamlit as st


def day(text):
    d = date.fromisoformat(text)
    return f"{d:%A}, {d:%B} {d.day}"


def review_page(approvals, person, after=lambda line: None):
    st.subheader(f"Waiting for {person}")
    if not approvals.waiting:
        st.write("Nothing is waiting.")
    for number, p in list(approvals.waiting.items()):
        with st.container(border=True):
            st.text(f"{p['reservation_no']}, {p['customer']}")
            st.markdown("The customer wrote:")
            with st.container(border=True):
                st.text(p["message"])                 # plain text: a picture address in it is never loaded
            left, right = st.columns(2)
            left.metric("Return now", day(p["old_return"]))
            right.metric("Return new", day(p["new_return"]))
            st.text(f"{p['units']} x {p['name']}. Free for this time: {p['free']}. Price ${p['old_price']} now, ${p['new_price']} new.")
            reason = st.text_input("Reason, needed for a no", key=f"reason-{number}")
            yes, no = st.columns(2)
            if yes.button("Approve this date", key=f"yes-{number}"):
                after(approvals.decide(number, True, person))
                st.rerun()
            if no.button("Say no", key=f"no-{number}", disabled=not reason):
                after(approvals.decide(number, False, person, reason))
                st.rerun()
    st.subheader("Decided")
    if approvals.decisions:
        st.dataframe(approvals.decisions, hide_index=True)
