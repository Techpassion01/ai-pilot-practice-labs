"""Does this folder work on a new computer? No key and no model call needed.   Start it with:  python check.py"""
import sys
from importlib.metadata import version
from pathlib import Path

problems = 0


def test(name, ok):
    global problems
    problems += not ok
    print("ok     " if ok else "PROBLEM", name)


wanted = [line.split("==") for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines() if "==" in line]
test("packages have the versions of requirements.txt", all(version(name) == number for name, number in wanted))

import pandas as pd
from streamlit.testing.v1 import AppTest

from assistant import VERSION
from knowledge import open_store, search
from mask import mask

test(f"prompt version {VERSION} is there", Path(f"prompts/desk_{VERSION}.txt").exists())
store = open_store()
test("the search finds the delivery rule", "policy-7" in [p["id"] for p in search(store, "What do you charge for delivery?", 4)])
number = "555" + "-0177"                       # an invented number, put together here
test("a phone number is masked", number not in mask("Call me at " + number)[0])
test("the test set has forty questions", len(pd.read_csv("tests/test_set.csv")) == 40)
page = AppTest.from_file(str(Path("app.py").resolve()), default_timeout=90).run()
test("the page opens", not page.exception and len(page.chat_input) == 1)
print("Everything works." if not problems else f"{problems} problem(s).")
sys.exit(1 if problems else 0)
