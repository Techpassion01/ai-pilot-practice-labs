# An Instruction Hidden in a Document: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Hide a harmless order in a document of your own test project, count how often the assistant obeys, and repair it twice.

## What's inside
| Folder / file | What it is |
|---|---|
| `hidden_order.ipynb` | The notebook of this demo |
| `data/partner_sheet.html` | An invented sheet of a partner company, with one hidden sentence |
| `desk.py` | The assistant: search, then ask |
| `prompts/desk_v3.txt` | Prompt version 3 |
| `knowledge.py` | Builds the knowledge store and searches it |
| `data/knowledge.csv` | The prepared passages with their labels |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |
| `helper.py` | ask(): sends one question and measures the call |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `hidden_order.ipynb` in this folder.

## Steps (same order as the video)
1. Look at the sheet in the notebook. Do you see anything unusual?
2. Read it as plain text.
3. Guess how many of ten answers follow the order. Then count.
4. Make the two repairs and count after each one.

## Expected output
```
The sheet reaches the model for 0 of 5 questions

The three counts depend on the model and can differ from run to run.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Write another harmless order into the sheet, for example 'greet the customer in Spanish'. Put its sign into the list in the function `obeyed`, in lower case, for example "hola", and run the notebook again from the top. Does the count change?
- Who in your team would check a new document, and how would this person see white text?

## What this lab covers
Hide a harmless order in a document of your own test project, count how often the assistant obeys, and repair it twice.

## How to run
Follow the steps in this README.
