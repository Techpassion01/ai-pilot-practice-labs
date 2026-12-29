"""A small helper for the rental desk notebooks: one function that asks the model and measures the call."""
import time
from dataclasses import dataclass

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()                 # reads the key from the .env file in the course folder

MODEL = "gpt-6-luna"          # change the model here, in one place

# US dollars for 1 million tokens, read on December 26, 2026. Check the price page before you rely on them.
PRICE_INPUT = 0.10
PRICE_CACHED = 0.01
PRICE_CACHE_WRITE = 0.125
PRICE_OUTPUT = 0.50


@dataclass
class Reply:
    text: str
    status: str               # "completed", or "incomplete" when the answer was cut off
    input_tokens: int
    output_tokens: int        # includes the hidden reasoning tokens
    reasoning_tokens: int
    seconds: float
    cost: float               # US dollars


def cost_of(usage):
    """The price of one call, from the usage numbers the API sends back."""
    details = usage.input_tokens_details
    cached = getattr(details, "cached_tokens", 0) or 0
    written = getattr(details, "cache_write_tokens", 0) or 0
    fresh = usage.input_tokens - cached - written
    total = (fresh * PRICE_INPUT + cached * PRICE_CACHED
             + written * PRICE_CACHE_WRITE + usage.output_tokens * PRICE_OUTPUT)
    return total / 1_000_000


def ask(question, instructions=None, effort="low", limit=4000):
    """Send one question, or a list of messages, and return the answer with its numbers."""
    client = OpenAI(timeout=60, max_retries=2)     # takes the key that load_dotenv() found
    start = time.perf_counter()
    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=question,
        reasoning={"effort": effort},
        max_output_tokens=limit,
        store=False,                               # do not keep the text for later calls
    )
    seconds = time.perf_counter() - start
    usage = response.usage
    return Reply(response.output_text, response.status, usage.input_tokens, usage.output_tokens,
                 usage.output_tokens_details.reasoning_tokens, seconds, cost_of(usage))
