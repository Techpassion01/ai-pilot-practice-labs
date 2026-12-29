# Test the Search, the Answer and the Tool Steps Separately: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Split one bad score into three parts that you can repair.

## What's inside
| Folder / file | What it is |
|---|---|
| `test_parts.ipynb` | The notebook of this demo |
| `desk.py` | The assistant: search, then ask |
| `grade.py` | Four checks for one answer |
| `data/test_set.csv` | The test set with forty questions |
| `prompts/desk_v3.txt` | Prompt version 3 |
| `prompts/desk_v5.txt` | Prompt version 5: version 3 plus a rule for gaps |
| `knowledge.py` | Builds the knowledge store and searches it |
| `data/knowledge.csv` | The prepared passages with their labels |
| `agent.py` | The agent of Section 9; only its tools and its rule are used here |
| `desk_tools.py` | The look-up tools; they only read |
| `data/fleet.csv` | Sample price list |
| `data/reservations.csv` | Sample reservations, invented |
| `data/tool_cases.json` | Eight questions with the right first tool step |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `test_parts.ipynb` in this folder.

## Steps (same order as the video)
1. Run the search test. It needs no model and costs nothing.
2. Run the answer test with the right passages.
3. Run the tool test and read the wrong lines.
4. Say for each number who has to repair what.

## Expected output
```
Search: 20 of 23
Answer: <number> of 23
Tool step: <number> of 8
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Search for 2 passages instead of 4 and run the search test again. Does anything change?
- Add a tool case from your own product.

## What this lab covers
Split one bad score into three parts that you can repair.

## How to run
Follow the steps in this README.
