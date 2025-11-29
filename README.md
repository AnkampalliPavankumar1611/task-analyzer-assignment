The Smart Task Analyzer is a mini web application built using **Django** and **Vanilla JavaScript** that helps users decide what tasks to work on first.  
Users paste a list of tasks with deadlines, importance, effort, and dependencies, and the system calculates a **priority score** to sort tasks from most urgent to least urgent.

This project demonstrates backend logic design, API development, and frontend integration.

---

## Features

- Accepts task input in **JSON** format
- Custom **priority scoring algorithm**
  - High weight for urgent & overdue tasks
  - Importance-based scoring
  - Bonus for quick tasks
  - Penalty for dependent tasks
- REST API endpoints for:
  - Analyzing tasks
  - Suggesting top priority tasks
- Clean frontend UI for testing and visualization
- Django unit tests for scoring logic and APIs

---

## Tech Stack

- **Backend:** Python 3, Django 5.x
- **Frontend:** HTML, CSS, JavaScript (Vanilla)
- **Database:** SQLite
- **Version Control:** Git & GitHub

---

## Project Structure

