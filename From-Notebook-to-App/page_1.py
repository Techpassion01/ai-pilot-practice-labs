"""A first page. It has a mistake on purpose: the quote loses its lines."""
import streamlit as st

from desk_tools import charge, fleet

st.title("Rental price")
machine = st.selectbox("Machine or tool", list(fleet["name"]))
days = st.number_input("Days", min_value=1, max_value=60, value=3)

equipment_no = fleet.index[fleet["name"] == machine][0]
price = charge(equipment_no, days)
st.metric("Rental charge", f"${price:,}")

lines = []                                    # this line runs again at every click
if st.button("Add to the quote"):
    lines.append({"machine": machine, "days": days, "price": price})

st.write(f"Lines in the quote: {len(lines)}")
