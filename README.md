# 🚫🍪 NOT a Cookie Clicker Lab
*Create something sweeter than cookies with Python*

Welcome to the **NOT Cookie Clicker Lab**, where we ditch plain cookies and whip up your own upgraded clicker-style game. This project invites creativity, experimentation, and at least one moment where you wonder why the cookie sprite is judging you.

---

## 🎯 Project Overview
In this assignment, you will:

- Build a simple clicker-style game using the provided starter materials
- Customize and expand your game mechanics
- Swap in unique assets to make the project truly yours
- Document your masterpiece using the provided slide deck

---

## 🛠️ Getting Started (Windows + VS Code)

1. **Open the project folder itself** in VS Code (File → Open Folder → the folder with `main.py`). Do not open a parent folder.
2. Open a terminal (Terminal → New Terminal) and create a virtual environment:
   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
3. Check that your terminal prompt now starts with `(.venv)`. If it does not, `pip install` went to the wrong Python.
4. Press **Ctrl+Shift+P** → **Python: Select Interpreter** → pick the one that says `.venv`.
5. Run `main.py`. A blank white window titled Pioneer Clicker should appear. That is Step 1; Steps 2 to 5 are on the Canvas page.

### 🧯 Common setup errors

| Error | Fix |
|---|---|
| `running scripts is disabled on this system` | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try activating again. |
| `ModuleNotFoundError: No module named 'pygame'` | Your venv is not active or not selected. Repeat steps 3 and 4, then `pip install -r requirements.txt`. |
| `FileNotFoundError: No file '...png' found` | The image is not in the same folder as `main.py`, or the filename is misspelled (`Cookie.PNG` is not `cookie.png`). |
| `python` opens the Microsoft Store | Use `py` instead of `python` to create the venv. |

Not sure which Python is running? This prints its location. It should end in `\.venv\Scripts\python.exe`:
```powershell
python -c "import sys; print(sys.executable)"
```

---

## 🏆 Points Breakdown

### ⭐ Core Requirements
- **15 points**  
  Create a fully functional version of your NOT Cookie Clicker game.

### 🔧 Bonus Features
- **2 points**  
  Add a brand new feature.

- **3 points**  
  Replace an existing asset or add a new one.

---

## 📸 Submission Checklist

You do **not** need to submit your code.

Instead, fill out the slide deck with:

- Screenshots
- Descriptions of your game
- Feature highlights
- Debugging storytime

📎 **Slide Deck Link:**  
[SLIDE DECK](https://uwplatt-my.sharepoint.com/:p:/g/personal/rhoded_uwplatt_edu/Ed_wpWbrbfdNoFEKy1ZebxcB7-gPVhZJB4cucKWK3P434A?rtime=dGcqdy0w3kg)

---

## 🎮 Tips for a Great Project

- Keep your theme consistent
- Test often
- Add creative flair
- Name variables responsibly
- Have fun and experiment

---

## 🧑‍💼 Professionalism Reminder

Ensure that all images, text, and other content remain appropriate and professional. Violations may result in point deductions.



 [SLIDE DECK](https://uwplatt-my.sharepoint.com/:p:/g/personal/rhoded_uwplatt_edu/Ed_wpWbrbfdNoFEKy1ZebxcB7-gPVhZJB4cucKWK3P434A?rtime=dGcqdy0w3kg)
