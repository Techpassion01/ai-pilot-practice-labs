"""The knowledge store of the rental desk: build it from data/knowledge.csv and search it."""
import re

import chromadb
import pandas as pd

# Only these passages may reach a customer: in force today, and not internal.
FOR_CUSTOMERS = {"$and": [{"status": "current"}, {"audience": "customer"}]}

SMALL_WORDS = set("""a an and any are as at be can do does for from get have how i if in is it its long me much my
of on one or our take the them there they this to us we what when where which who will with would you your""".split())


def build_store(chunks, name="rental_desk", folder=None):
    """Put the passages of a table into a Chroma collection. With a folder, the store stays on the disk."""
    client = chromadb.PersistentClient(path=folder) if folder else chromadb.EphemeralClient()
    if name in [collection.name for collection in client.list_collections()]:
        client.delete_collection(name)                       # always start clean, never mix two versions
    store = client.create_collection(name, configuration={"hnsw": {"space": "cosine"}})
    rows = chunks.to_dict("records")
    store.add(ids=[row["id"] for row in rows],
              documents=[row["text"] for row in rows],
              metadatas=[{key: str(value) for key, value in row.items() if key not in ("id", "text")} for row in rows])
    return store


def open_store(path="data/knowledge.csv"):
    """The store of the project, built from the prepared passages."""
    return build_store(pd.read_csv(path, dtype=str, keep_default_na=False))


def words(text):
    """The words that carry meaning, without a plural s: 'Two lifts?' gives {'two', 'lift'}."""
    found = re.findall(r"[a-z0-9]+(?:-[a-z0-9]+)*", text.lower())
    return {word[:-1] if len(word) > 3 and word.endswith("s") else word for word in found} - SMALL_WORDS


def by_meaning(store, question, k=3, where=FOR_CUSTOMERS):
    """The k passages closest in meaning, best first."""
    return store.query(query_texts=[question], n_results=k, where=where)["ids"][0]


def by_word(store, question, k=3, where=FOR_CUSTOMERS):
    """The k passages that share the most words with the question. A rare word counts more than a common one,
    and a passage with nothing but common words is left out."""
    passages = store.get(where=where)
    sets = [words(text) for text in passages["documents"]]
    scores = {}
    for number, passage in zip(passages["ids"], sets):
        shared = words(question) & passage
        score = sum(1 / sum(word in other for other in sets) for word in shared)
        if score > 0.3:
            scores[number] = score
    return sorted(scores, key=scores.get, reverse=True)[:k]


def by_both(store, question, k=3, where=FOR_CUSTOMERS):
    """Join the two lists: a passage that is high in both lists wins."""
    points = {}
    for found in (by_meaning(store, question, max(k, 10), where), by_word(store, question, max(k, 10), where)):
        for place, number in enumerate(found):
            points[number] = points.get(number, 0) + 1 / (place + 3)
    return sorted(points, key=points.get, reverse=True)[:k]


def search(store, question, k=3, where=FOR_CUSTOMERS):
    """The search of the project: ids, texts and labels of the best k passages."""
    numbers = by_both(store, question, k, where)
    found = store.get(ids=numbers)
    text = dict(zip(found["ids"], found["documents"]))
    labels = dict(zip(found["ids"], found["metadatas"]))
    return [{"id": number, "text": text[number], **labels[number]} for number in numbers]
