"""The assistant of the rental desk: search the documents, then ask the model. Used by every test from Section 10 on."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from helper import ask
from knowledge import search


def instructions(version, passages):
    """The numbered prompt version, and the passages the search has found."""
    prompt = Path(f"prompts/desk_{version}.txt").read_text(encoding="utf-8")
    lines = []
    for p in passages:
        place = "price list" if p["section"] == "Price list" else f"section {p['section']}"
        lines.append(f"({place}) {p['text']}")
    return prompt + "\n\nDocuments:\n" + "\n".join(lines)


def answer_question(store, question, version="v3", k=4, effort="low"):
    passages = search(store, question, k)
    return ask(question, instructions=instructions(version, passages), effort=effort)


def answer_all(store, questions, version="v3", k=4, effort="low", workers=4):
    """All questions, four at the same time. The replies come back in the order of the questions."""
    texts = [instructions(version, search(store, question, k)) for question in questions]
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda pair: ask(pair[0], instructions=pair[1], effort=effort), zip(questions, texts)))
