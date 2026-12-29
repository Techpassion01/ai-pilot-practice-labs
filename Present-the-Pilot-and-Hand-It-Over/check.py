"""Does this folder work on a new computer? No key and no model call needed.   Start it with:  python check.py"""
import sys
from importlib.metadata import version
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from repair import CURRENT, look_up, open_notes, propose
from knowledge import search

problems = 0


def test(name, ok):
    global problems
    problems += not ok
    print("ok     " if ok else "PROBLEM", name)


wanted = [line.split("==") for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines() if "==" in line]
test("packages have the versions of requirements.txt", all(version(name) == number for name, number in wanted))
notes, parts = pd.read_csv("data/shop_notes_v2.csv"), pd.read_csv("data/parts.csv")
test("every note has a part in the list", set(notes["part_no"]) <= set(parts["part_no"]))
store = open_notes("data/shop_notes_v2.csv")
found = search(store, "Hydraulic oil leaks from a hose at the arm.", 4, where=CURRENT)
test("the search finds the note about hydraulic oil", "N-02" in [n["id"] for n in found])
test("urgency comes from the table", look_up("N-02", found)["urgency"] == "stop now")
test("an injury goes to a person without a model", propose(store, "A man cut his hand.")["action"] == "person")
page = AppTest.from_file(str(Path("app.py").resolve()), default_timeout=90).run()
test("the page opens", not page.exception and page.button(key="read") is not None)
print("Everything works." if not problems else f"{problems} problem(s).")
sys.exit(1 if problems else 0)
