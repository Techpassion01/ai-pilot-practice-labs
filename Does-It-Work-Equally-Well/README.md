# Does It Work Equally Well for Everyone?: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Ask the same eight questions in four ways and compare how well each group is served.

## What's inside
| Folder / file | What it is |
|---|---|
| `four_ways.ipynb` | The notebook of this demo |
| `data/style_questions.csv` | Eight questions in four ways, with the right passage and the expected words; written for this course |
| `desk.py` | The assistant: search, then ask |
| `grade.py` | Four checks for one answer |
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
3. Start JupyterLab with `jupyter lab` and open `four_ways.ipynb` in this folder.

## Steps (same order as the video)
1. Read the four ways of one question. Who in your own team writes like this?
2. Write down which difference you would accept, before you run the test.
3. Test the search first, then the answers.
4. Read each failed answer and say what has to be repaired: search, prompt, or the expected words.

## Expected output
```
Right passage found, of 8:
plain              7
short              8
long               7
second language    8

Not found: late return, plain and long. The numbers of right answers depend on the model.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add a fifth way: a message with many typing mistakes.
- Which groups of users does your own product have, and which group is missing in your test set?

## What this lab covers
Ask the same eight questions in four ways and compare how well each group is served.

## How to run
Follow the steps in this README.
