# Read Two Weeks of Pilot Data: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Read a pilot log from the big picture down to single questions.

## What's inside
| Folder / file | What it is |
|---|---|
| `pilot_data.ipynb` | The notebook of this demo |
| `data/pilot_log.csv` | Two weeks of the pilot, invented; the passages come from the real search |
| `data/test_set.csv` | The test set with forty questions |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `pilot_data.ipynb` in this folder.

## Steps (same order as the video)
1. Look at the big picture and write down what you would tell the customer now.
2. Go to the topics. Does your message change?
3. Read the complaints of the worst topic before you choose a repair.
4. Write three findings, each with a number and a next step.

## Expected output
<!-- expected: pilot_data -->
```text
269 questions in 10 working days
  number        date          topic  \
0   L001  2027-02-08    late return   
1   L002  2027-02-08  opening hours   
2   L003  2027-02-08  damage waiver   
3   L004  2027-02-08    late return   
4   L005  2027-02-08       training   

                                                                               question  \
0           Is there a penalty if the compactor comes back after lunch instead of 9 AM?   
1                                                     Can I return the mixer on Sunday?   
2  If machine get damage, I pay all? This protection is inside of price or extra money?   
3                                                          1.5 hrs late = extra charge?   
4                                Does my new guy need training before he uses the lift?   

   seconds vote to_person  
0      1.0             no  
1      0.7             no  
2      1.8             no  
3      1.1             no  
4      1.4   up        no

Went to a person:         33%
No person, no complaint:  60%   (at most this share was solved)
Voted at all:             28%, and 45% of the votes are down
Median wait:              1.4 s, slowest 9.6 s
Model cost:               $0.04 for two weeks

            questions to_person  median_seconds  slowest
date                                                    
2027-02-08         14       14%            1.40      1.8
2027-02-09         17       24%            1.80      2.6
2027-02-10         21       38%            1.40      2.9
2027-02-11         24       29%            1.55      9.6
2027-02-12         27       41%            1.60      2.5
2027-02-15         28       43%            1.55      3.4
2027-02-16         31       32%            1.60      2.8
2027-02-17         33       30%            1.40      2.9
2027-02-18         36       31%            1.40      3.0
2027-02-19         38       39%            1.30      2.8

                           questions  to_person  down  up
topic                                                    
late return                       59         12    22   1
delivery                          63         40     8  12
extension or cancellation         27          0     1   6
breakdown                         10          8     1   1
price                             19          8     1   2
invoice                            7          7     1   0
deposit                            8          0     0   4
damage waiver                     21          0     0   4
fuel                              11          0     0   3
free machines                     16         15     0   5
opening hours                     10          0     0   2
training                          18          0     0   1

    number  \
21    L022   
44    L045   
45    L046   
51    L052   
69    L070   
77    L078   
116   L117   
118   L119   
126   L127   
149   L150   
152   L153   
161   L162   
171   L172   
173   L174   
192   L193   
205   L206   
214   L215   
239   L240   
241   L242   
248   L249   
254   L255   
267   L268   

                                                                                      question  \
21                          Can I bring it tomorrow morning instead of tonight without paying?   
44                Returned the lift at 7:30 AM instead of 5 PM yesterday, what will that cost?   
45                 Is there a penalty if the compactor comes back after lunch instead of 9 AM?   
51                                    What happens if I bring it back an hour and a half late?   
69                           We are three hours behind. What do you charge for the skid steer?   
77                                    What happens if I bring it back an hour and a half late?   
116                         Can I bring it tomorrow morning instead of tonight without paying?   
118               Returned the lift at 7:30 AM instead of 5 PM yesterday, what will that cost?   
126                         Can I bring it tomorrow morning instead of tonight without paying?   
149                                   What happens if I bring it back an hour and a half late?   
152                          We are three hours behind. What do you charge for the skid steer?   
161                             We bring the SL-26 back three hours late. What does that cost?   
171  My driver just called me, he is stuck in traffic on the interstate and he will not mak...   
173                             We bring the SL-26 back three hours late. What does that cost?   
192                                              What does it cost when we are two hours over?   
205               Returned the lift at 7:30 AM instead of 5 PM yesterday, what will that cost?   
214                          We are three hours behind. What do you charge for the skid steer?   
239  My driver just called me, he is stuck in traffic on the interstate and he will not mak...   
241               Returned the lift at 7:30 AM instead of 5 PM yesterday, what will that cost?   
248                                   What happens if I bring it back an hour and a half late?   
254                                   What happens if I bring it back an hour and a half late?   
267                                   What happens if I bring it back an hour and a half late?   

                                       passages  
21          policy-7 policy-6 policy-2 policy-1  
44       policy-1 price-SL-26 policy-2 policy-7  
45       policy-6 price-PC-90 policy-1 policy-8  
51          policy-7 policy-8 policy-6 policy-9  
69   price-SK-75 policy-10 policy-4 price-SL-26  
77          policy-7 policy-8 policy-6 policy-9  
116         policy-7 policy-6 policy-2 policy-1  
118      policy-1 price-SL-26 policy-2 policy-7  
126         policy-7 policy-6 policy-2 policy-1  
149         policy-7 policy-8 policy-6 policy-9  
152  price-SK-75 policy-10 policy-4 price-SL-26  
161      policy-7 price-SL-26 policy-4 policy-8  
171         policy-7 policy-4 policy-2 policy-6  
173      policy-7 price-SL-26 policy-4 policy-8  
192      policy-5 policy-7 policy-4 price-SK-75  
205      policy-1 price-SL-26 policy-2 policy-7  
214  price-SK-75 policy-10 policy-4 price-SL-26  
239         policy-7 policy-4 policy-2 policy-6  
241      policy-1 price-SL-26 policy-2 policy-7  
248         policy-7 policy-8 policy-6 policy-9  
254         policy-7 policy-8 policy-6 policy-9  
267         policy-7 policy-8 policy-6 policy-9

All questions about late return: found for 18 of 59
With a thumb down:               found for 1 of 22
Thumb down when it was missing:  21 | when it was found: 1

40 delivery questions went to a person. The most frequent ones:
question
Do you deliver to Zanesville?                              9
We are in Dayton, about 70 miles. Do you deliver there?    8
45 miles, two lifts, can you deliver on Monday?            6
Delivery to Mansfield possible, and what does it cost?     5
Our site is 38 miles away, can you bring the excavator?    5

                                                    finding  \
0  Late return: the rule was missing for 41 of 59 questions   
1          40 questions about long deliveries need a person   
2              Slow answers on 2027-02-11, up to 10 seconds   

                                   next step  
0         repair the search, then test again  
1  ask Ethan: a fixed price beyond 30 miles?  
2         agree on an alarm for waiting time

6 new test questions wait for Olivia
               Is there a penalty if the compactor comes back after lunch instead of 9 AM?
                                               I will not make it by five. How much extra?
                        Can I bring it tomorrow morning instead of tonight without paying?
My driver just called me, he is stuck in traffic on the interstate and he will not make...
              Returned the lift at 7:30 AM instead of 5 PM yesterday, what will that cost?
                         We are three hours behind. What do you charge for the skid steer?
```

## Troubleshooting
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Which finding is a repair, and which one is a question for the business?
- Only a few customers vote. How would you hear from the others?

## What this lab covers
Read a pilot log from the big picture down to single questions.

## How to run
Follow the steps in this README.
