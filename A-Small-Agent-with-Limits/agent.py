"""A small agent for the rental desk: a loop with tools and hard limits. It can read, never change."""
import json
from dataclasses import dataclass, field

from openai import OpenAI

from desk_tools import DAY, FREE_UNITS, GET_RESERVATION, SEARCH_DOCUMENTS, free_units, get_reservation
from helper import MODEL, cost_of
from knowledge import search

TOOLS = [SEARCH_DOCUMENTS, GET_RESERVATION, FREE_UNITS]
RULE = f"""You are the assistant of the Larkfield rental desk. {DAY}
Use the tools for every price, rule, reservation and free machine. Never guess a value.
You cannot reserve or change anything. When a change is needed, say that the desk does it: 555-0142.
Ask one short question when a detail is missing. Write at most 50 words."""
HAND_OVER = "I could not finish this. Please call the rental desk at 555-0142."


@dataclass
class Run:
    text: str = HAND_OVER
    stopped: str = "step limit"                  # "finished", "step limit", "cost limit" or "same step twice"
    steps: list = field(default_factory=list)    # tool, arguments and result of every step
    cost: float = 0.0


def use_tool(name, arguments, customer, store):
    """Only these three tools exist. The customer comes from the login, never from the model."""
    if name == "search_documents":
        return [{"id": p["id"], "text": p["text"]} for p in search(store, arguments["question"])]
    if name == "get_reservation":
        return get_reservation(arguments["reservation_no"], customer)
    if name == "free_units":
        return free_units(**arguments)
    return {"error": "There is no such tool."}


def run_agent(question, customer, store, max_steps=6, max_cost=0.01, rule=RULE, tools=TOOLS):
    client = OpenAI(timeout=60, max_retries=2)
    messages = [{"role": "user", "content": question}]
    run = Run()
    for _ in range(max_steps):
        response = client.responses.create(model=MODEL, instructions=rule, tools=tools, input=messages,
                                           parallel_tool_calls=False, reasoning={"effort": "low"},
                                           max_output_tokens=4000, store=False)
        run.cost += cost_of(response.usage)
        calls = [item for item in response.output if item.type == "function_call"]
        if not calls:
            run.text, run.stopped = response.output_text or HAND_OVER, "finished"
            return run
        if run.cost > max_cost:
            run.stopped = "cost limit"
            return run
        messages += response.output                  # the model needs its own steps back, also the reasoning
        for call in calls:
            arguments = json.loads(call.arguments)
            if [call.name, arguments] in [[step["tool"], step["arguments"]] for step in run.steps]:
                run.stopped = "same step twice"
                return run
            result = use_tool(call.name, arguments, customer, store)
            run.steps.append({"tool": call.name, "arguments": arguments, "result": result})
            messages.append({"type": "function_call_output", "call_id": call.call_id, "output": json.dumps(result)})
    return run
