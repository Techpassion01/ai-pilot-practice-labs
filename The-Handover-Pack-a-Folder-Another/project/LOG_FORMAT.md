# The log: pilot_log.jsonl

One line for each event, thirty days, readable only for the project team.

| Value | Meaning |
|---|---|
| time, kind | When, and what: answer, feedback, handover, approval, error |
| number | The same number in an answer and in its feedback |
| prompt_version | Which instructions the model had |
| question, answer | Masked text |
| passages | The passages the search has found |
| tools | The tools the model has asked for |
| amounts_to_check | Dollar amounts of the answer that stand neither in the passages nor in the prepared change |
| input_tokens, output_tokens, seconds, cost | The numbers of the calls, cost in US dollars |
| vote | up or down |
| person, reservation, new_return, outcome, reason | For an approval: who decided what |
