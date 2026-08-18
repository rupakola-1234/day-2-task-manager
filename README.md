Readme · MD
Task Manager (CLI)
A simple command-line Task Manager built with Python.

Tasks are stored in memory only — they reset every time you exit the program. No external dependencies.

Project Structure
task-manager/
├── README.md
├── requirements.txt
└── src/
    ├── main.py           # Entry point + menu
    └── task_manager.py   # Task and TaskManager classes
Requirements
Python 3.9 or newer
Setup (optional virtual environment)
bash
python3 -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows

pip install -r requirements.txt
Running the Application
From the task-manager/ directory:

bash
python src/main.py
Example Session
1. Add task
2. List tasks
3. Complete task
4. Delete task
5. Exit
Choose an option: 1
Task title: Write README
Task added.

Choose an option: 2
[ ] 1. Write README

Choose an option: 3
Task id to complete: 1
Task completed.

Choose an option: 5
Goodbye!