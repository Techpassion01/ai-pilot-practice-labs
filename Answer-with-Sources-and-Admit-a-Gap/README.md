# Answer with Sources, and Admit a Gap: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Search first, then let the model answer only from the passages, with a source for each statement.

## What's inside
| Folder / file | What it is |
|---|---|
| `answer_with_sources.ipynb` | The notebook of this demo |
| `knowledge.py` | Builds the knowledge store and searches it by word, by meaning, and by both |
| `data/knowledge_v1.csv` | The prepared passages, first version |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `answer_with_sources.ipynb` in this folder.

## Steps (same order as the video)
1. Read the rule and find the sentence for a gap.
2. Ask the first question and compare the passages with the answer.
3. Ask the three questions. Which one has no answer in the documents?
4. Open the source and compare it word by word.

## Expected output
```
29 passages

Then the answers, and one line for each source check:
ok: ...
gap admitted
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Ask a question whose answer you know is missing. Does the assistant admit it?
- Remove the gap sentence from the rule and ask about the credit cards again.

## What this lab covers
Search first, then let the model answer only from the passages, with a source for each statement.

## How to run
Follow the steps in this README.
