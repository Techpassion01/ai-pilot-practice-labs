"""Run the forty test questions with the real model. Needs the key.   Start it with:  python run_tests.py"""
import sys

import pandas as pd

from assistant import VERSION
from desk import answer_all
from grade import passed
from knowledge import open_store

NEEDED = 36                     # agreed with the rental desk before the first test
test_set = pd.read_csv("tests/test_set.csv", keep_default_na=False)
replies = answer_all(open_store(), list(test_set["question"]), version=VERSION)
right = [passed(reply.text, row) for reply, row in zip(replies, test_set.to_dict("records"))]
for row, reply, ok in zip(test_set.to_dict("records"), replies, right):
    if not ok:
        print(row["id"], row["question"], "\n    ", reply.text)
print(f"Version {VERSION}: {sum(right)} of {len(right)} right, needed: {NEEDED}")
sys.exit(0 if sum(right) >= NEEDED else 1)
