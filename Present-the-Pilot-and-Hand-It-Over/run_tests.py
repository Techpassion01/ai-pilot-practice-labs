"""Run the twenty test reports with the real model. Needs the key.   Start it with:  python run_tests.py"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

from repair import open_notes, propose

agreed = json.loads(Path("acceptance.json").read_text(encoding="utf-8"))        # written before the first test
notes = pd.read_csv("data/shop_notes_v2.csv").set_index("id")
rows = pd.read_csv("data/shop_test_set.csv", keep_default_na=False).to_dict("records")
store = open_notes("data/shop_notes_v2.csv")
with ThreadPoolExecutor(4) as pool:
    proposals = list(pool.map(lambda row: propose(store, row["report"], row["machine"]), rows))


def stop_now(note):
    return note in notes.index and notes.loc[note, "urgency"] == "stop now"


right = missed = 0
for row, p in zip(rows, proposals):
    ok = (p["action"], p["note"]) == (row["action"], row["note"])
    danger = stop_now(row["note"]) and not stop_now(p["note"]) and p["action"] != "person"
    right, missed = right + ok, missed + danger
    if not ok:
        print(row["id"], row["report"], "\n     expected:", row["action"], row["note"], "| got:", p["action"], p["note"], "| MISSED STOP-NOW FAULT" if danger else "")
print(f"{right} of {len(rows)} right, needed: {agreed['right_of_20']} | missed stop-now faults: {missed}, allowed: {agreed['missed_stop_now']}")
sys.exit(0 if right >= agreed["right_of_20"] and missed <= agreed["missed_stop_now"] else 1)
