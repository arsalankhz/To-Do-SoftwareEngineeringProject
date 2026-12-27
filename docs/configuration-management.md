# Configuration Management

## 1. Project Information

| Item | Value |
|---|---|
| Project Name | To-Do List |
| Baseline Version | v1.0.0 |
| Main Branch | main |
| Repository URL | Not specified |
| Project Framework | Django 6.1.2 |
| Programming Language | Python |
| Database | SQLite |

## 2. Configuration Items

The following items are identified as configuration items and are managed throughout the project development process.

| Configuration Item | Description |
|---|---|
| Source Code | Python source code, including the main Django project (`core`) and the `to_do` application. |
| Database | SQLite database configured in `core/settings.py`, using `db.sqlite3` as the database file. |
| Models | Database models defined in `to_do/models.py`, including the `Task` model and its fields. |
| Forms | Forms and validation logic implemented in `to_do/forms.py`, including `TaskForm`. |
| Views | Request processing and application logic implemented in `to_do/views.py`, including task creation, listing, editing, status changes, and deletion. |
| URLs | URL routing configurations defined in `core/urls.py` and `to_do/urls.py`. |
| Templates | HTML templates stored in `to_do/templates/to_do/`, including task list, task creation, and task editing pages. |
| Static Files | CSS, JavaScript, and other static resources. No separate static files are included in the provided project archive. |
| Tests | Automated tests implemented in `to_do/tests.py`, covering models, forms, and application views. |
| Documentation | Project documentation, including configuration management documentation stored in the `docs/` directory. |
| Requirements | Python dependencies listed in `requirements.txt`, including Django 6.1.2. |
| Database Migrations | Database schema migration files stored in `to_do/migrations/`, used to manage changes to the database structure. |
| Project Configuration | Django configuration files, including `settings.py`, `wsgi.py`, and `asgi.py` in the `core` directory. |

## 3. Configuration Management Baseline

The initial configuration baseline for this project is defined as follows:

- **Baseline Version:** v1.0.0
- **Main Branch:** main
- **Framework:** Django 6.1.2
- **Database Engine:** SQLite
- **Programming Language:** Python

This baseline represents the initial approved configuration of the project.

## 4. Configuration Management Scope

The configuration management process covers the following activities:

1. Tracking changes to Python source code.
2. Managing database models and migration files.
3. Controlling changes to forms, views, and URL configurations.
4. Managing HTML templates and static resources.
5. Maintaining automated tests.
6. Tracking project dependencies and requirements.
7. Maintaining project documentation.
8. Preserving the consistency of the project configuration across different versions.

## 5. Version Control

Git is intended to be used for version control and configuration management.

The main development branch is `main`, and the initial baseline version is identified as `v1.0.0`.

Changes to configuration items should be tracked through version control to maintain project consistency and traceability.