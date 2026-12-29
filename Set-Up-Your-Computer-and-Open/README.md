# Set Up Your Computer and Open the Course Files: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Set up the main course folder that every later exercise uses, and run your first notebook.

## What's inside
| Folder / file | What it is |
|---|---|
| `check_setup.ipynb` | The notebook of this demo |
| `data/` | Sample price list of the rental desk |
| `requirements.txt` | Packages of the course, with their versions |
| `COMMANDS.md` | Every command shown in the video, in order |

## Prerequisites
- A computer with Windows 11, macOS or Linux, and the right to install programs
- About 2 GB of free space and an internet connection

## Setup
1. Follow COMMANDS.md from top to bottom, once.
2. Keep the folder `ai-course`: every later exercise is unzipped into it.

## Steps (same order as the video)
1. Install the Python install manager from python.org, then Python 3.14 with it (see COMMANDS.md).
2. Make the folder `ai-course` and the virtual environment (see COMMANDS.md).
3. Unzip these files into it and name the folder `set-up`.
4. Install the packages and start JupyterLab.
5. Open `check_setup.ipynb` and run each cell with Shift + Enter.

## Expected output
<!-- expected: setup -->
```text
Python 3.14.10
jupyterlab 4.7.0
openai 3.76.1
pandas 3.1.2
chromadb 1.5.9
streamlit 1.69.0

10 kinds of equipment in the price list
  equipment_no                  name  day_rate
0       MX-210  Mini excavator 1.7 t       240
1        SK-75            Skid steer       260
2        SL-19    Scissor lift 19 ft       130

Hello, rental desk
```

## Troubleshooting
- `py` is not recognized -> close the terminal and open a new one after the installation
- `py install` says that the command is unavailable because this is the legacy py.exe -> an older Python Launcher is still installed: remove 'Python Launcher' in Installed Apps, open a new terminal and try again
- PowerShell does not let you activate the environment -> use the Command Prompt instead, or read the message about script execution with your IT team
- `ModuleNotFoundError` -> the virtual environment is not active, or `python -m pip install -r set-up/requirements.txt` has not been run in it

## Try it yourself
- Add a cell that prints the number of tools and machines you see in the price list.
- Close JupyterLab, open it again, and run the notebook from the top.

## What this lab covers
Set up the main course folder that every later exercise uses, and run your first notebook.

## How to run
Open a terminal in this folder and follow `COMMANDS.md` in order. The sections are:

1. Windows: install Python 3.14 and check it
2. Windows: make the main folder and the virtual environment
3. Windows: install the packages and start JupyterLab
4. macOS and Linux: the same steps
