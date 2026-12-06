# Software Quality Engineering Labs

| | |
|---|---|
| **Course** | Software Quality Engineering (Software Testing and Quality Assurance Lab) |
| **Student Name** | Laiba Aleem |
| **Roll Number** | CSC-23F-158 |
| **Section** | 7C (Evening) |
| **Lab Instructor** | Hassan Raza |
| **Tools** | Python 3, Selenium WebDriver, Google Chrome, unittest |

## Lab Summary

| Lab | Topic | Task | Description |
|---|---|---|---|
| Lab-01 | Browser Launch & Navigation | Task-01 | Launch Chrome, open Google, print title and URL |
|  |  | Task-02 | Navigate between pages using back, forward and refresh |
| Lab-02 | Locating Web Elements | Task-01 | Locate elements with ID, NAME, CLASS_NAME and TAG_NAME |
|  |  | Task-02 | Locate elements with XPath and CSS selectors |
| Lab-03 | Interacting with Form Elements | Task-01 | Exercise 3 – Fill and verify the registration form |
|  |  | Task-02 | Exercise 4 – Checkbox state verification |
|  |  | Task-03 | Exercise 5 – Radio button selection |
|  |  | Task-04 | Exercise 6 – Dropdown selection by text, index and value |
| Lab-04 | Handling Alerts & Pop-ups | Task-01 | Handle simple, timer, confirm and prompt alerts |
|  |  | Task-02 | Dismiss a confirm dialog and print the page result |
|  |  | Task-03 | Enter name in a prompt and verify the response |
| Lab-05 | Waiting Mechanisms (Basic) | Task-01 | Explicit waits for each dynamic button |
|  |  | Task-02 | Timing comparison of implicit vs explicit wait |
| Lab-06 | Taking Screenshots | Task-01 | Screenshots of 3 different websites |
|  |  | Task-02 | Element screenshot of a website header |
|  |  | Task-03 | Timestamped screenshot on test failure (unittest) |
| Lab-07 | Form Validation using Selenium | Task-01 | Task 19 – Required fields left empty |
|  |  | Task-02 | Task 20 – Phone field rejects alphabets |
|  |  | Task-03 | Task 21 – Password confirmation mismatch |

## Repository Structure

```
Software-Quality-Engineering-Labs/
├── README.md
├── requirements.txt
├── run_all.py
├── Lab-01/ ... Lab-07/
│   ├── Tasks/
│   │   ├── Task-01/   (source code of task 1)
│   │   └── Task-02/ ...
│   └── Output/
│       ├── screenshots/   (browser screenshots taken by the scripts)
│       └── results/       (terminal output of each task)
```

## How to Run

```bash
pip install -r requirements.txt
python run_all.py            # runs every task of every lab
python run_all.py Lab-04     # runs one lab only
```

Each script saves its screenshots in `Lab-XX/Output/screenshots/` and `run_all.py`
saves each task's terminal output in `Lab-XX/Output/results/`.
