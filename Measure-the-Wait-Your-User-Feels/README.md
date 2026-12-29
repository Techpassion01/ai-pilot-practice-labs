# Measure the Wait Your User Feels: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Measure the wait at three points and see why streaming helps.

## What's inside
| Folder / file | What it is |
|---|---|
| `measure_wait.ipynb` | The notebook of this demo |
| `desk.py` | The assistant: search, then ask |
| `data/test_set.csv` | The test set with forty questions |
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
3. Start JupyterLab with `jupyter lab` and open `measure_wait.ipynb` in this folder.

## Steps (same order as the video)
1. Say aloud when the text starts and when it ends, then read the measured times.
2. Measure ten questions.
3. Write one sentence for the customer with the median and the slowest answer.
4. Compare the three levels of effort.

## Expected output
```
A table with three lines: search, first word, last word.
Your times depend on your connection and on the hour.
```

## Troubleshooting
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Run the notebook at another time of the day. What changes?
- Ask for a long answer of 200 words. Which of the two times grows?

## What this lab covers
Measure the wait at three points and see why streaming helps.

## How to run
Follow the steps in this README.
