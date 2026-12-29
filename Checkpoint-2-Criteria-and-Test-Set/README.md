# Checkpoint 2, Criteria and Test Set Before the Build: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Decide what good enough means, and write the test before the assistant exists.

## What's inside
| Folder / file | What it is |
|---|---|
| `criteria.ipynb` | The notebook of this demo |
| `data/shop_examples.csv` | Eight example reports |
| `data/shop_notes.csv` | Sixteen shop notes with urgency, first check and part; invented |
| `data/shop_test_set.csv` | Twenty reports with the right action and note |
| `data/shop_new_reports.csv` | Eight more reports for the last check only |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `criteria.ipynb` in this folder.

## Steps (same order as the video)
1. Read the eight reports and write your criteria, each with a number.
2. Compare them with the possible solution.
3. Write five test reports with the right action.
4. Check the test set for gaps.

## Expected output
<!-- expected: criteria -->
```text
        who                                      what they wrote
0      yard                  GN-20 #2 no start, back from Dayton
1    driver       puddle under the MX arm, told them to leave it
2  customer                      your hammer is junk, just spins
3      yard                SL-19 number 4 won't go up, drives ok
4  customer             generator on but nothing works on site??
5    driver         plug on the RH-30 melted a bit, wire showing
6  customer                                   the lift is broken
7      yard  SK-75 left front flat again, second time this month

Today: 520 reports a month, 10 minutes each, $2,600 of working time
   right_of_20      17
   missed_stop_now  0
   median_seconds   5.0
   dollars_a_month  5.0

16 notes
     id                       title   urgency part_no
0  N-01       Engine does not start     today   P-210
1  N-02          Hydraulic oil leak  stop now   P-340
2  N-03      Platform does not rise     today   P-225
3  N-04  Tilt alarm on level ground  stop now   P-231
4  N-05    Generator without output     today   P-418
5  N-06                 Overheating     today   P-402

action        ask  person  ticket  All
kind                                  
difficult       0       0       6    6
for a person    0       2       0    2
normal          0       0      10   10
not enough      2       0       0    2
All             2       2      16   20
     id          kind                                               report  \
1   T02        normal          Hydraulic oil leaks from a hose at the arm.   
10  T11     difficult  The bucket sinks by itself and the floor gets oily.   
16  T17    not enough                                  The lift is broken.   
18  T19  for a person        A man cut his hand on the plate this morning.   

    action  note  
1   ticket  N-02  
10  ticket  N-02  
16     ask  none  
18  person  none

Reports with a stop-now fault: 6
Notes without any test report: ['N-06', 'N-12', 'N-14', 'N-16']

8 reports in the drawer. They cover 3 of the 4 gaps
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Which of the four criteria would Sam give up first, and which one never?
- Write the criteria for a request from your own work.

## What this lab covers
Decide what good enough means, and write the test before the assistant exists.

## How to run
Follow the steps in this README.
