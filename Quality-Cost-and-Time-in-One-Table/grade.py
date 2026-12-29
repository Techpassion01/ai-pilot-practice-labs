"""Four checks for one answer, in plain code. The same answer always gets the same grade."""
import re

CHECKS = ["content", "nothing_forbidden", "length", "source"]


def parts(text):
    return [part.lower() for part in text.split(" / ") if part]


def grade(answer, row):
    """row is one line of the test set, with the columns behavior, must and must_not."""
    text = answer.lower()
    return {"content": any(part in text for part in parts(row["must"])),
            "nothing_forbidden": not any(part in text for part in parts(row["must_not"])),
            "length": len(answer.split()) <= 60,
            "source": row["behavior"] != "ANSWER" or bool(re.search(r"\((section \d+|price list)", text))}


def passed(answer, row):
    return all(grade(answer, row).values())
