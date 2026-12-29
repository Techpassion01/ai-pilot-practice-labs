# From Notebook to App: Exercise Files

> These files were run end to end when this course was made (December 2026) with the versions listed under Prerequisites. Newer versions usually work; if a command or output looks different, check the tool's current documentation.

## What you'll practice
Turn three notebook lines into a small page and find out why it forgets.

## What's inside
| Folder / file | What it is |
|---|---|
| `first_page.ipynb` | The notebook of this demo |
| `page_1.py` | The first page; it forgets the quote on purpose |
| `page_2.py` | The same page; it keeps the quote |
| `.streamlit/config.toml` | Settings of the page: only this computer can open it |
| `desk_tools.py` | The look-up tools; they only read |
| `data/fleet.csv` | Sample price list |
| `data/reservations.csv` | Sample reservations, invented |
| `requirements.txt` | Packages of the course, with their versions |

## Prerequisites
- Python 3.14 and the main course folder from Section 2, with its virtual environment

## Setup
1. Unzip this folder into your main course folder.
2. Open a terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`.
3. Start JupyterLab with `jupyter lab` and open `first_page.ipynb` in this folder.

## Steps (same order as the video)
1. Run the notebook cell with the price.
2. Read `page_1.py` and find the three lines from the notebook.
3. Open a second terminal in the main course folder and activate the virtual environment. Windows: `.venv\Scripts\activate`. macOS and Linux: `source .venv/bin/activate`. Go into this folder and run `streamlit run page_1.py`. Click twice on the button.
4. Stop it with Ctrl+C and start `page_2.py`. Click twice again.

## Expected output
<!-- expected: first_page -->
```text
Scissor lift 19 ft, 3 days: $390

"""A first page. It has a mistake on purpose: the quote loses its lines."""
import streamlit as st

from desk_tools import charge, fleet

st.title("Rental price")
machine = st.selectbox("Machine or tool", list(fleet["name"]))
days = st.number_input("Days", min_value=1, max_value=60, value=3)

equipment_no = fleet.index[fleet["name"] == machine][0]
price = charge(equipment_no, days)
st.metric("Rental charge", f"${price:,}")

lines = []                                    # this line runs again at every click
if st.button("Add to the quote"):
    lines.append({"machine": machine, "days": days, "price": price})

st.write(f"Lines in the quote: {len(lines)}")

page_1.py | charge $720
  after click 1 -> Lines in the quote: 1
  after click 2 -> Lines in the quote: 1

-lines = []                                    # this line runs again at every click
+if "lines" not in st.session_state:           # only at the very first run
+    st.session_state.lines = []
-    lines.append({"machine": machine, "days": days, "price": price})
+    st.session_state.lines.append({"machine": machine, "days": days, "price": price})
+lines = st.session_state.lines
+if lines:
+    st.table(lines)
+    st.write(f"Together: \\${sum(line['price'] for line in lines):,}")

page_2.py | charge $720
  after click 1 -> Lines in the quote: 1
  after click 2 -> Lines in the quote: 2
```

## Troubleshooting
- The page does not open by itself -> open the address that the terminal shows, usually http://localhost:8501
- `Port 8501 is already in use` -> another app is still running; stop it with Ctrl+C in its terminal
- `FileNotFoundError` for a file in `data` -> start the app from inside this folder, not from the folder above it
- `ModuleNotFoundError` -> the virtual environment is not active, or its packages are missing: go to the folder of this lecture and run `python -m pip install -r requirements.txt`

## Try it yourself
- Add a button that empties the quote.
- Add a machine to the quote, so that it is not empty. Then reload the browser page. What happens to the quote, and why?

## What this lab covers
Turn three notebook lines into a small page and find out why it forgets.

## How to run
Follow the steps in this README.
