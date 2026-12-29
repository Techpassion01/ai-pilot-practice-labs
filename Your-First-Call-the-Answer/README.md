# Your First Call, the Answer and the Usage: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Send your first question to a model from Python, read the usage and work out the price.

## What's inside
| Folder / file | What it is |
|---|---|
| `first_call.ipynb` | The notebook of this demo |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment
- Your own OpenAI API key with credit, in the .env file of your main course folder (made in Section 2)

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `first_call.ipynb` in this folder.

## Steps (same order as the video)
1. Run the first cell to load your key.
2. Run the question and read the answer.
3. Read the usage and the price.
4. Ask the question about the late fee and judge the answer.

## Expected output
```
An answer in two sentences, then three token numbers and a price far below one cent.
The last answer cannot be right except by chance: the model has never seen the policy.
```

## Troubleshooting
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Ask for one sentence instead of two and compare the output tokens.
- Ask about the late fee of your own company. What does the model make up?

## What this lab covers
Send your first question to a model from Python, read the usage and work out the price.

## How to run
Follow the steps in this README.

See `CHANGES.md` for what was corrected compared with the first version of these files.
