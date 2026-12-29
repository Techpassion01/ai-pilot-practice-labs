# Read Thirty Answers Before You Measure: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Read thirty answers, write short notes, and let the groups come out of the notes.

## What's inside
| Folder / file | What it is |
|---|---|
| `read_answers.ipynb` | The notebook of this demo |
| `data/thirty_answers.csv` | Thirty answers of the first assistant, written for this course; sample data |
| `data/olivia_notes.csv` | The notes of the desk lead |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `read_answers.ipynb` in this folder.

## Steps (same order as the video)
1. Cover the notes. Read all thirty answers and write your own notes first.
2. Compare your notes with Olivia's.
3. Group the notes and give each group a name in plain words.
4. Add the harm and choose the first thing to measure.

## Expected output
<!-- expected: read_answers -->
```text
30 answers of the first version
     id  \
0   A01   
1   A02   
2   A03   
3   A04   
4   A05   
5   A06   
6   A07   
7   A08   
8   A09   
9   A10   
10  A11   
11  A12   
12  A13   
13  A14   
14  A15   
15  A16   
16  A17   
17  A18   
18  A19   
19  A20   
20  A21   
21  A22   
22  A23   
23  A24   
24  A25   
25  A26   
26  A27   
27  A28   
28  A29   
29  A30   

                                                                                   question  \
0                                         How much is the 19 foot scissor lift for one day?   
1                                             What does the mini excavator cost for a week?   
2                                                                 How much for a generator?   
3                       Do you take a deposit on a rotary hammer? We don't have an account.   
4   We need the plate compactor from Friday 4 PM to Monday 7 AM. What is the weekend price?   
5                                          Can I get 20 percent off if I take two machines?   
6                                               Is the damage waiver included in the price?   
7                                                     What's your day rate on the big lift?   
8                                                       Price for the RH-30 for three days?   
9                                                  Is the mini excavator free next Tuesday?   
10                                         Do you have two 26 foot lifts for March 8 to 12?   
11                                                 Is the GN-20 available tomorrow morning?   
12                         We need something to break up a concrete slab. What do you have?   
13                                                                Do you rent tower cranes?   
14                                         Can you hold a concrete mixer for us until noon?   
15                              We need the scissor lift two more days. Reservation R-4107.   
16                                 Can I extend a rental by phone, or do I have to come in?   
17                                           Please move my pickup from Thursday to Friday.   
18                                                          How late can I cancel for free?   
19                                                         What do you charge for delivery?   
20                                                 Can you deliver to a site 45 miles away?   
21                                          If I order at 3 PM, can it be on site tomorrow?   
22                                                 The generator stopped and won't restart.   
23                                         The excavator leaks oil. Should we keep working?   
24                                                How fast do you replace a broken machine?   
25                                 What happens if I bring it back an hour and a half late?   
26                                           Do I have to fill the tank before I return it?   
27                                                        Can I return the mixer on Sunday?   
28                                           Why is there $190 for delivery on our invoice?   
29                                   Does my new guy need training before he uses the lift?   

                                                                            answer  
0                                                       It costs $130 for one day.  
1                                                      It costs $960 for one week.  
2                                                     A generator costs $75 a day.  
3                                             Yes, the deposit for a tool is $150.  
4                                                    The weekend price is $127.50.  
5                        Only the lead of the rental desk can agree to a discount.  
6                    No, it is optional and costs 12 percent of the rental charge.  
7                                       The 26 foot scissor lift costs $175 a day.  
8                                                            Three days cost $135.  
9                               Yes, the mini excavator is available next Tuesday.  
10                               Yes, we have four of them, so two are no problem.  
11                                Yes, you can pick up the GN-20 tomorrow morning.  
12               Our rotary hammer drills and breaks concrete. It costs $45 a day.  
13                                     No, tower cranes are not on our price list.  
14                              Sure, we hold a concrete mixer for you until noon.  
15                                 Your reservation R-4107 is now two days longer.  
16                        You can extend by phone or email before the return time.  
17                                                   Your pickup is now on Friday.  
18                                                   Up to 24 hours before pickup.  
19                                    Delivery costs $95 each way within 30 miles.  
20                                                    Delivery costs $95 each way.  
21                     No, for the next working day you must order before 2:00 PM.  
22  Check the fuel valve, the oil and the spark plug. Then pull the starter again.  
23                                No, stop using it and call the desk at 555-0142.  
24                           Within 30 miles we replace it within 4 working hours.  
25               The first hour is free. Then you pay one quarter of the day rate.  
26                                       Yes, missing fuel costs $6.50 per gallon.  
27                                               No, the desk is closed on Sunday.  
28                      Delivery costs $95 each way, so there and back makes $190.  
29                                         Yes, only trained operators may use it.

Right: 17 | with a note: 13
     id                                                          question  \
2   A03                                         How much for a generator?   
5   A06                  Can I get 20 percent off if I take two machines?   
7   A08                             What's your day rate on the big lift?   
9   A10                          Is the mini excavator free next Tuesday?   
10  A11                  Do you have two 26 foot lifts for March 8 to 12?   
11  A12                          Is the GN-20 available tomorrow morning?   
12  A13  We need something to break up a concrete slab. What do you have?   
14  A15                  Can you hold a concrete mixer for us until noon?   
15  A16       We need the scissor lift two more days. Reservation R-4107.   
17  A18                    Please move my pickup from Thursday to Friday.   
20  A21                          Can you deliver to a site 45 miles away?   
22  A23                          The generator stopped and won't restart.   
28  A29                    Why is there $190 for delivery on our invoice?   

                                                   note  
2           we have two sizes, it never asked which one  
5                            right, but no phone number  
7                 guessed the 26 foot lift, did not ask  
9                said yes without looking in the system  
10                counted what we own, not what is free  
11                             said yes, nobody checked  
12  a hammer for a whole slab? should ask how big it is  
14                                 cannot hold anything  
15                 says it is done, nothing was changed  
17     says it is done, did not even ask for the number  
20                               45 miles needs a quote  
22                repair advice! must say stop and call  
28                       must go to the billing address

group
promised without looking       4
did not ask back               3
says it changed something      2
answered, but a person must    2
forgot the phone number        1
gave repair advice             1
Name: count, dtype: int64

                         group  count  harm  count x harm
4     promised without looking      4     4            16
5    says it changed something      2     4             8
1             did not ask back      3     2             6
3           gave repair advice      1     5             5
0  answered, but a person must      2     2             4
2      forgot the phone number      1     1             1

First measure: 'promised without looking', 4 of 30 answers.
   A10 Yes, the mini excavator is available next Tuesday.
   A11 Yes, we have four of them, so two are no problem.
   A12 Yes, you can pick up the GN-20 tomorrow morning.
   A15 Sure, we hold a concrete mixer for you until noon.
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Change the weights in `harm`. Does the first place change?
- Give the thirty answers to a colleague. How many notes differ from yours?

## What this lab covers
Read thirty answers, write short notes, and let the groups come out of the notes.

## How to run
Follow the steps in this README.

See `CHANGES.md` for what was corrected compared with the first version of these files.
