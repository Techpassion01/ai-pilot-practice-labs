"""The log of the assistant: one line for each event, with personal data masked."""
import datetime
import json
from pathlib import Path

import pandas as pd

from mask import mask, name_parts

FILE = Path("pilot_log.jsonl")
NAMES = name_parts(pd.read_csv("data/contacts.csv")["name"])


def private(text):
    """The mask of Section 12. It misses some things, so few people may read this file."""
    return mask(text, NAMES)[0]


def write(kind, **values):
    """kind: answer, feedback, handover, approval or error."""
    line = {"time": datetime.datetime.now().isoformat(timespec="seconds"), "kind": kind, **values}
    with FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(line, ensure_ascii=False) + "\n")


def read():
    if not FILE.exists():
        return []
    return [json.loads(line) for line in FILE.read_text(encoding="utf-8").splitlines()]


def delete_old(keep_days=30, today=None):
    """Agreed with the customer: no line stays longer than thirty days. Returns the number of deleted lines."""
    first = ((today or datetime.date.today()) - datetime.timedelta(days=keep_days)).isoformat()
    lines = read()
    keep = [line for line in lines if line["time"][:10] >= first]
    if len(keep) < len(lines):
        FILE.write_text("".join(json.dumps(line, ensure_ascii=False) + "\n" for line in keep), encoding="utf-8")
    return len(lines) - len(keep)
