# Assignment Tracker CLI

A command-line application built with Python and SQLite to help students track homework, monitor due dates, and calculate average grades.

## Features
* **Add Assignments:** Log new tasks with a subject, assignment name, and validated due date (`YYYY-MM-DD`).
* **Smart Viewing & Overdue Alerts:** Displays active assignments sorted by the earliest due date and automatically flags overdue tasks with `[OVERDUE]`.
* **Complete & Grade Tracking:** Mark assignments as completed with an optional numeric grade, or skip grading.
* **Grade Average Calculator:** Automatically calculates your current grade average across all graded, completed assignments.
* **Manage & Reset:** Remove individual assignments by ID or wipe the entire database cleanly with a confirmation prompt.

## Built With
* **Python 3** (Standard Library: `sqlite3`, `datetime`)
* **SQLite** (Local persistent storage)

## How to Run
1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd your-repo-name
   ```

2. **Run the script:**
   ```bash
   python main.py
   ```
   *(Note: Replace `main.py` with whatever you named your Python file. A local `my_database.db` file will be created automatically on first run.)*

## Usage
Once running, select an option from the menu using numbers `1` through `7`:
1. **Add:** Enter subject, name, and due date.
2. **View:** List all incomplete assignments sorted by due date.
3. **Remove:** Delete a specific assignment using its ID.
4. **Complete:** Mark an assignment done and optionally record a grade.
5. **Grade average:** View your average score across graded work.
6. **Reset all:** Clear all saved assignments and reset ID counters.
7. **Exit:** Safely close the database and quit.
