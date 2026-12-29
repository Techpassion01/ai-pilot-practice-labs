"""The assistant behind the page: the conversation goes in, an answer with its passages and numbers comes out."""
import re

from desk import instructions
from helper import ask
from knowledge import search

VERSION = "v3"                # the prompt version, in one place


def find_passages(store, messages):
    """After a question back, the customer writes only 'the big one'. Then the question before belongs to the search."""
    questions = [m["content"] for m in messages if m["role"] == "user"]
    asked_back = len(messages) > 2 and "?" in messages[-2]["content"]
    return search(store, " ".join(questions[-2:]) if asked_back else questions[-1], 4)


def reply(store, messages):
    """messages: the whole conversation, the new question last. The model sees the last six."""
    passages = find_passages(store, messages)
    talk = [{"role": m["role"], "content": m["content"]} for m in messages[-6:]]
    answer = ask(talk, instructions=instructions(VERSION, passages))
    return {"text": answer.text or "I could not finish this. Please call the desk at 555-0142.", "passages": passages,
            "input_tokens": answer.input_tokens, "output_tokens": answer.output_tokens,
            "seconds": round(answer.seconds, 2), "cost": answer.cost}


def cited(text, passages):
    """The passages the answer names, like (section 7) or (price list)."""
    low = text.lower()
    return [p for p in passages if ("price list" in low if p["section"] == "Price list" else re.search(rf"section {p['section']}\b", low))]
