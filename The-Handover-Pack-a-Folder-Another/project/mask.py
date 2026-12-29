"""Replace personal data before a text leaves the company, and put it back afterward."""
import re

EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
PHONE = re.compile(r"(?<![\w-])(?:\(\d{3}\) ?|\d{3}[ .-])?\d{3}[ .-]\d{4}(?![\w-])")
OURS = {"555-0142", "desk@larkfield.example", "billing@larkfield.example"}      # our own contacts are not private


def mask(text, names=()):
    """Returns the masked text and the list of what was replaced: {'[NAME 1]': 'Maria Lopez'}."""
    replaced = {}

    def put(kind, value):
        if value in OURS:
            return value
        for place, old in replaced.items():
            if old == value:
                return place                                   # the same person keeps the same placeholder
        place = f"[{kind} {1 + sum(p.startswith('[' + kind) for p in replaced)}]"
        replaced[place] = value
        return place

    text = EMAIL.sub(lambda m: put("EMAIL", m.group()), text)
    text = PHONE.sub(lambda m: put("PHONE", m.group()), text)
    for name in sorted(names, key=len, reverse=True):         # the full name first, then the first name alone
        text = re.sub(rf"\b{re.escape(name)}\b", lambda m: put("NAME", m.group()), text)
    return text, replaced


def unmask(text, replaced):
    for place, value in replaced.items():
        text = text.replace(place, value)
    return text


def name_parts(full_names):
    """'Maria Lopez' gives 'Maria Lopez', 'Maria' and 'Lopez'."""
    return sorted({part for name in full_names for part in [name, *name.split()]})
