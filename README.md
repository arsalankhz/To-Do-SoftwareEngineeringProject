Persian To-Do List
A lightweight, Persian-language task management web application built with Django. The interface is right-to-left (RTL) and uses a dark theme. Users can create tasks, view the task list, and mark tasks as completed or pending.
Features
·	Create a task with a title and optional description.
·	View all tasks in a task list.
·	Toggle a task between Pending and Completed.
·	Automatically record the task creation time.
·	Record the completion time when a task is marked as completed, and clear it if the task is marked as pending again.
·	Display success messages after task creation.
·	Validate task titles and descriptions before saving.
·	Persian interface with RTL layout and responsive styling.
·	SQLite database for local development.
Tech Stack
·	Backend: Python, Django 6.1.2
·	Database: SQLite
·	Frontend: Django Templates, HTML, CSS
·	Font: Vazirmatn (loaded from Google Fonts)
Project Structure
phaze 1/
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── to_do/
│   ├── migrations/
│   ├── templates/
│   │   └── to_do/
│   │       ├── task_list.html
│   │       └── create_task.html
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── db.sqlite3
├── manage.py
└── requirements.txt

Requirements
·	Python version compatible with Django 6.1 (Python 3.12 or newer recommended).
·	pip
Installation and Setup
1. Clone or Extract the Project
If you downloaded the ZIP archive, extract it and open a terminal in the directory containing manage.py.
2. Create a Virtual Environment
Linux / macOS
python3 -m venv venv
source venv/bin/activate

Windows (PowerShell)
py -m venv venv
.\venv\Scripts\Activate.ps1

3. Install Dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

4. Apply Database Migrations
python manage.py migrate

5. Start the Development Server
python manage.py runserver

Open the following address in your browser:
http://127.0.0.1:8000/

Application Routes
URL	Name	Description
/	to_do:list	Displays all tasks.
/create/	to_do:create	Displays the form for creating a task.
/task/<task_id>/toggle/	to_do:toggle_status	Changes a task's status. This endpoint accepts POST requests.
/admin/	Django admin	Django's administration interface.

Data Model
The application currently has one model: Task.
Field	Type	Description
title	CharField	Required task title, stored with a maximum database length of 200 characters.
description	TextField	Optional task description.
status	CharField	Either pending or completed; defaults to pending.
created_at	DateTimeField	Set automatically when the task is created.
completed_at	DateTimeField	Set when the task is completed; otherwise empty.

Form Validation
The application uses Django's ModelForm validation to ensure that task data is valid before it is saved to the database.
Title Validation
·	The title is required and cannot be empty.
·	The title must contain at least 3 characters.
·	The title cannot exceed 100 characters.
Description Validation
·	The description is optional.
·	If provided, the description must contain at least 5 characters.
Validation Behavior
·	Invalid form submissions are rejected and the task is not saved.
·	Validation errors are returned to the form so users can correct their input.
·	Validated data is saved only after all validation checks pass.
Usage
1.	Open the home page to see the task list.
2.	Select Create Task to add a new task.
3.	Enter a title and, optionally, a description.
4.	Submit the form to save the task.
5.	Use the status control in the task list to mark a task as completed or return it to pending.
Django Admin (Optional)
To create an administrator account:
python manage.py createsuperuser

Then run the development server and visit:
http://127.0.0.1:8000/admin/

Development Notes
·	The project is configured to use Persian (fa) as its language and Asia/Tehran as its time zone.
·	The default database is SQLite, stored in db.sqlite3.
·	The templates contain their CSS directly, so no separate frontend build process is required.
·	The project includes a local venv in the supplied archive, but virtual environments should generally not be committed or shared. Create a fresh environment using the instructions above instead.
