# Build the Demo App: Exercise Files

> **Please read first.** These exercise files were prepared for this demo in a lab setup, using fictional sample data. They match Streamlit and the OpenAI API with GPT-6 Luna as it looked when this course was made (December 2026). Software tools change their screens, menus, features and plans often, so some steps may not work exactly as shown. If something looks different, follow the idea of the step and check the tool's current help pages. AI tools word their answers differently on every run.

## What you'll practice
Read a chat page of about forty lines, start it, and have a short conversation with it.

## What's inside
| Folder / file | What it is |
|---|---|
| `app.py` | The chat page |
| `assistant.py` | Conversation in, answer with its passages out |
| `.streamlit/config.toml` | Settings of the page: only this computer can open it |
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
3. Go into this folder and start the page with `streamlit run app.py`. The browser opens it; stop it with Ctrl+C in the terminal.

## Steps (same order as the video)
1. Read `app.py` from top to bottom. Which lines run at every click, and which only once?
2. Start the page with `streamlit run app.py`.
3. Ask one clear question, then one where a detail is missing, and answer the question back.
4. Ask something the documents do not hold.

## Expected output
```
A chat page at http://localhost:8501. The words of the answers differ from run to run.
```

## Troubleshooting
- The page does not open by itself -> open the address that the terminal shows, usually http://localhost:8501
- `Port 8501 is already in use` -> another app is still running; stop it with Ctrl+C in its terminal
- `FileNotFoundError` for a file in `data` -> start the app from inside this folder, not from the folder above it
- The first search takes long -> Chroma downloads its small search model once; after that it runs without a network
- An error that names `tokenizers` -> another version is installed; go to the folder of this lecture and run `python -m pip install -r requirements.txt` again
- `Missing credentials` or `AuthenticationError` -> the .env file is missing, is not in this folder or the main course folder, or holds a wrong key; correct it, then stop the page with Ctrl+C in the terminal and start it again
- `RateLimitError` with the code `credit_balance_exhausted` or a `spend_limit_exceeded` code -> the credit or your own limit is used up; running the cell again does not help
- Your answers and numbers differ from the video -> that is normal: a model words its answers differently on every run
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Change the title and the note for your own product.
- Remove the line with `st.cache_resource`. How long does each answer take now?

## What this lab covers
Read a chat page of about forty lines, start it, and have a short conversation with it.

## How to run
Follow the steps in this README.
