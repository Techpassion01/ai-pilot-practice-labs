"""A small test copy of the reservation system. It runs only on this computer and forgets every change when it stops.

    GET  /reservations/R-4107              read a reservation
    PUT  /reservations/R-4107/return       set the return date: {"return": "2027-02-06"}
    POST /reservations/R-4107/add-days     add days: {"days": 2}     (kept to show why this is risky)
    GET  /changes                          every change since the start
Both changes need the header Approved-By with the name of a person who may approve.
"""
import json
import threading
from datetime import date, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from desk_tools import free_units, reservations

APPROVERS = {"Olivia Hart"}


class TestDesk(ThreadingHTTPServer):
    def __init__(self, port):
        super().__init__(("127.0.0.1", port), Handler)       # 127.0.0.1: nobody outside this computer can reach it
        self.records = reservations.copy()
        self.changes = []
        self.lock = threading.Lock()

    def show(self, number):
        row = self.records.loc[number]
        return {"reservation_no": number, "equipment_no": row["equipment_no"], "units": int(row["units"]),
                "pickup": row["pickup"], "return": row["return"], "status": row["status"]}

    def set_return(self, number, new_return, person):
        """Returns a status code and a message. The same request a second time changes nothing."""
        row = self.records.loc[number]
        if row["return"] == new_return:
            return 200, self.show(number)
        found = free_units(row["equipment_no"], row["pickup"], new_return, without=number, records=self.records)
        if "error" in found:
            return 400, found
        if row["status"] not in ("out", "reserved") or found["free"] < row["units"]:
            return 409, {"error": "Not possible: the machine is reserved by somebody else, or the rental is over."}
        self.changes.append({"reservation_no": number, "old_return": row["return"], "new_return": new_return, "approved_by": person})
        self.records.loc[number, "return"] = new_return
        return 200, self.show(number)


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def reply(self, status, content):
        body = json.dumps(content).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def number(self):
        parts = self.path.strip("/").split("/")
        known = len(parts) > 1 and parts[0] == "reservations" and parts[1] in self.server.records.index
        return parts[1] if known else None

    def do_GET(self):
        with self.server.lock:
            if self.path == "/changes":
                self.reply(200, self.server.changes)
            elif self.number():
                self.reply(200, self.server.show(self.number()))
            else:
                self.reply(404, {"error": "Not found."})

    def change(self, action):
        body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        person, number = self.headers.get("Approved-By", ""), self.number()
        with self.server.lock:
            if not number or not self.path.endswith("/" + action):
                self.reply(404, {"error": "Not found."})
            elif person not in APPROVERS:
                self.reply(403, {"error": "A change needs the approval of a person who may approve."})
            else:
                if action == "add-days":
                    old = date.fromisoformat(self.server.records.loc[number, "return"])
                    new_return = (old + timedelta(days=int(body["days"]))).isoformat()
                else:
                    new_return = str(body.get("return", ""))
                self.reply(*self.server.set_return(number, new_return, person))

    def do_PUT(self):
        self.change("return")

    def do_POST(self):
        self.change("add-days")


def start(port=8210):
    """Start the test desk in the background. Port 0 takes any free port."""
    server = TestDesk(port)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server


if __name__ == "__main__":
    print("Test desk on http://127.0.0.1:8210  Stop it with Ctrl+C.")
    TestDesk(8210).serve_forever()
