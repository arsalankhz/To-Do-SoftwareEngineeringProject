# Persian To-Do List

A lightweight, Persian-language task management web application built with **Django**. The application features a responsive right-to-left (RTL) interface with a dark theme. Users can create, edit, view, prioritize, and manage their tasks.

## Features

- Create tasks with a title and optional description.
- View all tasks in a task list.
- Edit existing tasks.
- Delete tasks.
- Toggle tasks between **Pending** and **Completed**.
- Assign a priority level to each task:
  - **Low**
  - **Medium**
  - **High**
- Automatically assign **Medium** priority to new tasks unless another priority is selected.
- Preserve existing tasks during database migrations and assign them the default Medium priority.
- Automatically record task creation time.
- Record completion time when a task is marked as completed, and clear it when the task returns to pending.
- Display success messages after task operations.
- Validate task titles and descriptions before saving.
- Provide a Persian interface with RTL layout and responsive styling.

## What's New in v1.1.0

Version 1.1.0 introduces task priority management.

### New Features
- Added three task priority levels: Low, Medium, and High.
- Added priority selection when creating a task.
- Added support for changing task priority when editing a task.
- Set Medium as the default priority.
- Updated the task model and forms to support priority management.

### Database Changes
- Added a `priority` field to the Task model.
- Applied a database migration to preserve existing task records.
- Existing tasks receive Medium priority by default.

### Testing
- Added automated tests for default task priority.
- Added automated tests for updating task priority.
- Performed final application checks before release.

## Tech Stack

- **Backend:** Python, Django
- **Database:** SQLite
- **Frontend:** Django Templates, HTML, CSS
- **Font:** Vazirmatn (loaded from Google Fonts)
- **Version Control:** Git and GitHub

## Project Structure

```text
To-Do-SoftwareEngineeringProject/
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── to_do/
│   ├── migrations/
│   ├── templates/
│   │   └── to_do/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── tests.py
│   └── admin.py
├── docs/
│   └── impact-analysis.md
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure above is representative. Actual files and directories may vary depending on the project implementation.*

## Requirements

- Python 3.12 or newer (compatible with the installed Django version).
- pip

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/arsalankhz/To-Do-SoftwareEngineeringProject.git
cd To-Do-SoftwareEngineeringProject
```

### 2. Create a Virtual Environment

**Linux / macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (PowerShell)**

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

### 5. Run Tests

```bash
python manage.py test
```

### 6. Start the Development Server

```bash
python manage.py runserver
```

Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## Application Routes

| URL | Name | Description |
|---|---|---|
| `/` | `to_do:list` | Displays all tasks. |
| `/create/` | `to_do:create` | Displays the task creation form. |
| `/task/<task_id>/edit/` | `to_do:edit` | Displays the task editing form. |
| `/task/<task_id>/toggle/` | `to_do:toggle_status` | Changes task status. Accepts POST requests. |
| `/task/<task_id>/delete/` | `to_do:delete` | Deletes a task. Accepts POST requests. |
| `/admin/` | Django admin | Provides the administration interface. |

## Data Model

The application currently has one primary model: `Task`.

| Field | Type | Description |
|---|---|---|
| `title` | `CharField` | Required task title, with a maximum database length of 200 characters. |
| `description` | `TextField` | Optional task description. |
| `status` | `CharField` | Either `pending` or `completed`; defaults to `pending`. |
| `priority` | `CharField` | One of `low`, `medium`, or `high`; defaults to `medium`. |
| `created_at` | `DateTimeField` | Automatically set when the task is created. |
| `completed_at` | `DateTimeField` | Set when the task is completed; otherwise empty. |

### Priority Levels

| Value | Display Name | Description |
|---|---|---|
| `low` | Low | Tasks with low urgency. |
| `medium` | Medium | Tasks with normal priority; the default value. |
| `high` | High | Tasks requiring greater attention. |

## Form Validation

The application uses Django's `ModelForm` validation to ensure that task data is valid before it is saved.

### Title Validation

- The title is required and cannot be empty.
- The title must contain at least **3 characters**.
- The title cannot exceed **100 characters**.

### Description Validation

- The description is optional.
- If provided, the description must contain at least **5 characters**.

### Priority Validation

- Priority must be one of the predefined values: Low, Medium, or High.
- If no priority is selected, Medium is assigned by default.

### Validation Behavior

- Invalid form submissions are rejected, and the task is not saved.
- Validation errors are returned to the form so users can correct their input.
- Validated data is saved only after all validation checks pass.

## Usage

1. Open the home page to see the task list.
2. Select **Create Task** to add a new task.
3. Enter a title and, optionally, a description.
4. Select a priority level: Low, Medium, or High.
5. Submit the form to save the task.
6. View the assigned priority in the task list.
7. Edit a task to update its title, description, or priority.
8. Use the status control to mark a task as completed or return it to pending.
9. Delete tasks when they are no longer needed.

## Django Admin (Optional)

To create an administrator account:

```bash
python manage.py createsuperuser
```

Then run the development server and visit:

```text
http://127.0.0.1:8000/admin/
```

## Testing

The project includes automated tests for task priority functionality.

Run all tests using:

```bash
python manage.py test
```

The test suite covers:

- Default priority assignment.
- Updating an existing task's priority.
- Other implemented application behaviors.

## Database Migrations

Whenever model changes are introduced, create and apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Existing task records are preserved when the priority field is introduced. Their priority is initialized to Medium.

## Development Notes

- The project is configured to use Persian (`fa`) as its language.
- The configured time zone is `Asia/Tehran`.
- The default database is SQLite.
- The templates contain their CSS directly, so no separate frontend build process is required.
- Virtual environments should not be committed to the repository.
- Sensitive configuration values, especially Django's `SECRET_KEY`, should be stored in environment variables rather than committed to a public repository.

## Version History

| Version | Description |
|---|---|
| `v1.0.0` | Initial release of the Persian To-Do List application. |
| `v1.1.0` | Added task priority management with Low, Medium, and High levels. |

## License

No license has been specified for this project yet.
