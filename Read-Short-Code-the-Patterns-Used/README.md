# Read Short Code, the Patterns Used in This Course: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Recognize the five patterns behind most of the code in this course, and change them.

## What's inside
| Folder / file | What it is |
|---|---|
| `read_code.ipynb` | The notebook of this demo |
| `data/` | Sample price list of the rental desk |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `read_code.ipynb` in this folder.

## Steps (same order as the video)
1. Run the notebook from top to bottom and say aloud what each cell does.
2. Change the number of days in the last program and run it again.

## Expected output
<!-- expected: patterns -->
```text
Rental charge: 390

Number of questions: 3
The first one: How much is the 19 foot scissor lift for one day?

- How much is the 19 foot scissor lift for one day?
- How much for a generator?
- The generator stopped and won't restart.

can wait:      How much is the 19 foot scissor lift for one day?
can wait:      How much for a generator?
CALL THE DESK: The generator stopped and won't restart.

3 days:  390
5 days:  390
9 days:  650

Mini excavator 1.7 t - 3 days: 720
Skid steer - 3 days: 780
Scissor lift 19 ft - 3 days cost the week rate: 390
Scissor lift 26 ft - 3 days cost the week rate: 525
Generator 7 kW - 3 days cost the week rate: 225
Generator 20 kW - 3 days cost the week rate: 420
Air compressor 185 cfm - 3 days cost the week rate: 360
Plate compactor - 3 days cost the week rate: 255
Concrete mixer 9 cu ft - 3 days cost the week rate: 210
Rotary hammer - 3 days cost the week rate: 135
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or `python -m pip install -r set-up/requirements.txt` has not been run in it

## Try it yourself
- Add a fourth question to the list. Which cells show it when you run them again?
- Change the condition so that it finds the word generator.

## What this lab covers
Recognize the five patterns behind most of the code in this course, and change them.

## How to run
Follow the steps in this README.
