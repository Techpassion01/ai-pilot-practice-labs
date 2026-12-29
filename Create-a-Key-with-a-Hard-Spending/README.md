# Create a Key with a Hard Spending Limit: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match JupyterLab and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Create a key with a monthly limit and keep it in a `.env` file that is never shared.

## What's inside
| Folder / file | What it is |
|---|---|
| `check_key.ipynb` | The notebook of this demo |
| `requirements.txt` | Packages of the course, with their versions |
| `.env.example` | Pattern for the .env file; holds no key |

## Prerequisites
- The main course folder from the set-up lecture
- An API account with a small prepaid credit

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `check_key.ipynb` in this folder.

## Steps (same order as the video)
1. Sign in to your API account and check that auto-reload is off.
2. Create a project and a key for this course.
3. Set a hard monthly limit on the key.
4. Copy `.env.example` to `.env` in your main course folder and put the key in.
5. Run `check_key.ipynb`.

## Expected output
```
Key found. It has <number> characters.
The key works. Model: gpt-6-luna
```

## Troubleshooting
- No key found -> the file must be called exactly `.env`, without `.txt`, and sit in the main course folder
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then restart the notebook kernel
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Rename the .env file for a moment, restart the kernel and run the notebook. Read the message, then change the name back.
- Write down who in your team should get a warning before the limit is reached.

## What this lab covers
Create a key with a monthly limit and keep it in a `.env` file that is never shared.

## How to run
Follow the steps in this README.
