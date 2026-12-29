# Set Up Your Computer and Open the Course Files: Commands

Every command shown in the video, in order, and the folder it runs in:

- **Part 1:** any folder.
- **Part 2:** start in the folder that will hold your course folder, for example Documents. `mkdir` and `cd` run there; every command after `cd ai-course` runs in `ai-course`.
- **Part 3:** `ai-course`, with the virtual environment active. Before you install the packages, unzip these exercise files into `ai-course` and name their folder `set-up`.
- **Part 4:** the first command in any folder, the line with `mkdir` in the folder that will hold your course folder, every command after it in `ai-course`. Unzip the exercise files before you install the packages, as in part 3.

## 1. Windows: install Python 3.14 and check it

```powershell
py install 3.14
py -V:3.14 --version
```

## 2. Windows: make the main folder and the virtual environment

```powershell
mkdir ai-course
cd ai-course
py -V:3.14 -m venv .venv
.venv\Scripts\activate
```

## 3. Windows: install the packages and start JupyterLab

```powershell
python -m pip install -r set-up/requirements.txt
jupyter lab
```

## 4. macOS and Linux: the same steps

```bash
python3.14 --version
mkdir ai-course && cd ai-course
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r set-up/requirements.txt
jupyter lab
```
