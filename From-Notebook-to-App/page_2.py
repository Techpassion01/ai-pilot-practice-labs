"""The same page. The quote now lives in the session state and keeps its lines."""
import streamlit as st

from desk_tools import charge, fleet

st.title("Rental price")
machine = st.selectbox("Machine or tool", list(fleet["name"]))
days = st.number_input("Days", min_value=1, max_value=60, value=3)

equipment_no = fleet.index[fleet["name"] == machine][0]
price = charge(equipment_no, days)
st.metric("Rental charge", f"${price:,}")

if "lines" not in st.session_state:           # only at the very first run
    st.session_state.lines = []
if st.button("Add to the quote"):
    st.session_state.lines.append({"machine": machine, "days": days, "price": price})

lines = st.session_state.lines
st.write(f"Lines in the quote: {len(lines)}")
if lines:
    st.table(lines)
    st.write(f"Together: \\${sum(line['price'] for line in lines):,}")
