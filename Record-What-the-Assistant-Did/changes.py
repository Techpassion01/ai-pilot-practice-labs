"""Changes to a reservation: the model prepares, a person decides, and only then our code writes."""
import datetime
import json
import threading
import time
import urllib.error
import urllib.request

from openai import OpenAI

import desk_server
import desk_tools
from desk_tools import DAY, FREE_UNITS, GET_RESERVATION, charge, definition, free_units, get_reservation
from helper import MODEL, cost_of

PREPARE = definition(
    "prepare_extension",
    "Prepare a later return date for a reservation. This changes nothing: a person must approve it first.",
    {"reservation_no": {"type": "string", "description": "Like R-4107"},
     "new_return": {"type": "string", "description": "The new return date, like 2027-02-08"}})
TOOLS = [GET_RESERVATION, FREE_UNITS, PREPARE]
START = "You are the assistant of the Larkfield rental desk. Write at most 40 words. For everything else name the phone number 555-0142."
RULE = f"""{DAY} The customer is signed in, and you have three tools for this customer's reservations.
Use get_reservation and free_units instead of handing over when the question is about a certain reservation or a free machine.
Use prepare_extension when the customer wants to keep a machine longer. It changes nothing.
When the extension is possible, say that the request now waits for the rental desk. Never say that something has been changed or reserved."""
HAND_OVER = "I could not finish this. Please call the rental desk at 555-0142."


def days(first, last):
    return (datetime.date.fromisoformat(last) - datetime.date.fromisoformat(first)).days


def prepare_extension(reservation_no, new_return, customer):
    """A proposal with everything the reviewer needs. It writes nothing."""
    record = get_reservation(reservation_no, customer)
    if "error" in record:
        return record
    found = free_units(record["equipment_no"], record["pickup"], new_return, without=reservation_no)
    if "error" in found:
        return found
    if new_return <= record["return"] or record["status"] not in ("out", "reserved"):
        return {"error": "The new date is not later than the old one, or the rental is over."}
    price = lambda last: charge(record["equipment_no"], days(record["pickup"], last)) * record["units"]
    return {"reservation_no": reservation_no, "customer": customer, "name": record["name"], "units": record["units"],
            "old_return": record["return"], "new_return": new_return, "free": found["free"], "possible": found["free"] >= record["units"],
            "old_price": price(record["return"]), "new_price": price(new_return)}


def use_tool(name, arguments, customer):
    if name == "get_reservation":
        return get_reservation(arguments["reservation_no"], customer)
    if name == "free_units":
        return free_units(**arguments)
    if name == "prepare_extension":
        return prepare_extension(**arguments, customer=customer)
    return {"error": "There is no such tool."}


def ask_with_tools(messages, customer, instructions=START, max_steps=4):
    """The loop of Section 9, with a tool that prepares. A possible proposal comes back separately, for the reviewer."""
    client = OpenAI(timeout=60, max_retries=2)
    talk = [{"role": m["role"], "content": m["content"]} for m in messages[-6:]]
    result = {"text": HAND_OVER, "steps": [], "proposal": None, "input_tokens": 0, "output_tokens": 0, "cost": 0.0}
    start = time.perf_counter()
    for _ in range(max_steps):
        response = client.responses.create(model=MODEL, instructions=instructions + "\n\n" + RULE, tools=TOOLS, input=talk,
                                           parallel_tool_calls=False, reasoning={"effort": "low"}, max_output_tokens=4000, store=False)
        result["input_tokens"] += response.usage.input_tokens
        result["output_tokens"] += response.usage.output_tokens
        result["cost"] += cost_of(response.usage)
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            result["text"] = response.output_text or HAND_OVER
            break
        talk += response.output
        for call in calls:
            arguments = json.loads(call.arguments)
            found = use_tool(call.name, arguments, customer)
            result["steps"].append({"tool": call.name, "arguments": arguments})
            if call.name == "prepare_extension" and found.get("possible"):
                result["proposal"] = found
            talk.append({"type": "function_call_output", "call_id": call.call_id, "output": json.dumps(found)})
    result["seconds"] = round(time.perf_counter() - start, 2)
    return result


class Approvals:
    """The proposals that wait, and every decision with a name and a time."""

    def __init__(self):
        self.server = desk_server.start(port=0)
        self.server.records = desk_tools.reservations        # the tools read the same records as the test desk
        self.waiting, self.decisions, self.lock = {}, [], threading.Lock()

    def add(self, proposal, message):
        with self.lock:
            number = 1 + len(self.waiting) + len(self.decisions)
            self.waiting[number] = {**proposal, "message": message}
        return number

    def status(self, number):
        """What the customer may read about a request."""
        if number in self.waiting:
            return f"Request {number} waits for the rental desk. Nothing has been changed yet."
        line = next((line for line in self.decisions if line["number"] == number), None)
        if line and line["outcome"] == "changed":
            return f"Request {number} is approved. The new return date is {line['new_return']}."
        return f"Request {number} was not carried out. The desk explains it to you: 555-0142."

    def decide(self, number, approve, person, reason=""):
        """Runs once for each proposal, also after a double click."""
        with self.lock:
            proposal = self.waiting.pop(number, None)
            if proposal is None:
                return None
            outcome = self.send(proposal, person) if approve else "rejected"
            line = {"number": number, "time": datetime.datetime.now().isoformat(timespec="seconds"), "person": person,
                    "reservation": proposal["reservation_no"], "new_return": proposal["new_return"], "outcome": outcome, "reason": reason}
            self.decisions.append(line)
        return line

    def send(self, proposal, person):
        """The only place in this app that writes to the reservation system."""
        address = f"http://127.0.0.1:{self.server.server_port}/reservations/{proposal['reservation_no']}/return"
        request = urllib.request.Request(address, data=json.dumps({"return": proposal["new_return"]}).encode(), method="PUT",
                                         headers={"Approved-By": person})
        try:
            with urllib.request.urlopen(request, timeout=10) as answer:
                return "changed" if json.load(answer)["return"] == proposal["new_return"] else "check by hand"
        except urllib.error.HTTPError as error:
            return "refused by the system: " + json.load(error)["error"]
