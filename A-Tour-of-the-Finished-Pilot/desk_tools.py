"""The look-up tools of the rental desk. They only read: nothing in this file changes a record."""
from datetime import date

import pandas as pd

TODAY = date(2027, 2, 3)          # the fixed day of the sample case
DAY = f"Today is {TODAY:%A}, {TODAY:%B} {TODAY.day}, {TODAY.year}."

fleet = pd.read_csv("data/fleet.csv").set_index("equipment_no")
reservations = pd.read_csv("data/reservations.csv").set_index("reservation_no")


def charge(equipment_no, days):
    """The rental charge: a week never costs more than the week rate."""
    item = fleet.loc[equipment_no]
    weeks, rest = divmod(days, 7)
    return int(weeks * item["week_rate"] + min(rest * item["day_rate"], item["week_rate"]))


def get_reservation(reservation_no, customer):
    """One reservation, but only for the customer it belongs to."""
    if reservation_no not in reservations.index or reservations.loc[reservation_no, "customer"] != customer:
        return {"error": "No reservation with this number for this customer."}      # the same text in both cases
    row = reservations.loc[reservation_no]
    return {"reservation_no": reservation_no, "equipment_no": row["equipment_no"],
            "name": fleet.loc[row["equipment_no"], "name"], "units": int(row["units"]),
            "pickup": row["pickup"], "return": row["return"], "status": row["status"]}


def free_units(equipment_no, first_day, last_day, without=None, records=None):
    """How many units nobody has reserved between two days. Dates look like 2027-02-08."""
    try:
        start, end = date.fromisoformat(first_day), date.fromisoformat(last_day)
    except ValueError:
        return {"error": "A date must look like 2027-02-08."}
    if equipment_no not in fleet.index:
        return {"error": "Unknown equipment number."}
    if start > end:
        return {"error": "The first day is after the last day."}
    records = reservations if records is None else records
    busy = 0
    for number, row in records.iterrows():
        overlaps = row["pickup"] <= last_day and row["return"] >= first_day
        if row["equipment_no"] == equipment_no and row["status"] in ("out", "reserved") and overlaps and number != without:
            busy += int(row["units"])
    owned = int(fleet.loc[equipment_no, "units"])
    return {"equipment_no": equipment_no, "first_day": first_day, "last_day": last_day,
            "free": max(owned - busy, 0), "owned": owned}


EQUIPMENT = ", ".join(f"{number} = {name}" for number, name in fleet["name"].items())


def definition(name, description, fields):
    """The description of a tool, in the form the API expects."""
    return {"type": "function", "name": name, "description": description, "strict": True,
            "parameters": {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}}


GET_RESERVATION = definition(
    "get_reservation",
    "Read one reservation of the signed-in customer. Use it when the customer gives a reservation number.",
    {"reservation_no": {"type": "string", "description": "Like R-4107"}})

FREE_UNITS = definition(
    "free_units",
    "Count the free units of one machine or tool between two days. Use it for every question about availability.",
    {"equipment_no": {"type": "string", "enum": list(fleet.index), "description": EQUIPMENT},
     "first_day": {"type": "string", "description": "Like 2027-02-08"},
     "last_day": {"type": "string", "description": "Like 2027-02-12"}})

SEARCH_DOCUMENTS = definition(
    "search_documents",
    "Search the rental policy and the price list. Use it for prices and rules.",
    {"question": {"type": "string", "description": "What you want to know, in a few words"}})
