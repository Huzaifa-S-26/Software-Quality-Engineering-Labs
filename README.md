# Software Quality Engineering Labs

| | |
|---|---|
| **Course** | Software Quality Engineering |
| **Student Name** | Huzaifa Saleem |
| **Registration Number** | BSE-24F-615 |
| **Semester / Section** | V / B |
| **Department** | Software Engineering |
| **Lab Instructor** | Hassan Raza ([@Hassan-Raza0](https://github.com/Hassan-Raza0)) |

## About this repository

This single repository holds all my Software Quality Engineering lab work. The labs cover test automation with **Python** and **Selenium WebDriver** on Google Chrome. Each lab has its own folder, each task has its own subfolder under `Tasks/`, and `Output/` holds the screenshots and console results.

## Completed labs

| Lab | Topic | Tasks |
|---|---|---|
| [Lab-01](Lab-01) | Browser launch and navigation (`get`, `back`, `forward`, `refresh`, `quit`) | 4 |
| [Lab-02](Lab-02) | Locating elements (`By.TAG_NAME`, `ID`, `NAME`, `CSS_SELECTOR`, `XPATH`) | 4 |
| [Lab-03](Lab-03) | Interacting with form elements (text, checkbox, radio, dropdown) | 4 |
| [Lab-04](Lab-04) | Handling JavaScript alerts, confirm and prompt dialogs | 3 |
| [Lab-05](Lab-05) | Waiting mechanisms (implicit and explicit waits) | 2 |

## Repository structure

```
Software-Quality-Engineering-Labs/
├── README.md
├── Lab-01/  Tasks/Task-01..04   Output/{screenshots,results}
├── Lab-02/  Tasks/Task-01..04   Output/{screenshots,results}
├── Lab-03/  Tasks/Task-01..04   Output/{screenshots,results}
├── Lab-04/  Tasks/Task-01..03   Output/{screenshots,results}
└── Lab-05/  Tasks/Task-01..02   Output/{screenshots,results}
```

## Lab descriptions and task mapping

**Lab 01 - Website navigation.** Task-01 = Exercise 3 (three websites, title and URL), Task-02 = Exercise 4 (back twice, forward once), Task-03 = Exercise 5 (refresh and compare titles), Task-04 = Exercise 6 (combined navigation).

**Lab 02 - Locators.** Task-01 = Exercise 3 (count links on Wikipedia), Task-02 = Exercise 4 (username field by ID, NAME and CSS), Task-03 = Exercise 5 (text inputs via CSS selector), Task-04 = XPath table cell (2nd `td` in the 3rd `tr`).

**Lab 03 - Form elements.** Task-01 = Exercise 3 (registration form), Task-02 = Exercise 4 (checkbox state), Task-03 = Exercise 5 (radio buttons), Task-04 = Exercise 6 (dropdown by text, index and value).

**Lab 04 - Alerts and pop-ups.** Task-01 = simple alert, Task-02 = confirm dialog (dismiss), Task-03 = prompt dialog.

**Lab 05 - Waits.** Task-01 = implicit wait, Task-02 = explicit wait (`element_to_be_clickable`).

## How to run

```bash
python -m pip install -U selenium
python Lab-01/Tasks/Task-01/task_01_three_website_navigation.py
```

Python 3 and Google Chrome are required.
