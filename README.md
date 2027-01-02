# Dormitory management system

A Django web app for running a university dormitory: students, buildings, rooms, room assignments, payments and maintenance requests, backed by MySQL.

## What it does

- Dashboard with counts of buildings, rooms, students and pending maintenance requests.
- Tabs for room status, recent students, maintenance requests and recent payments.
- Add, view, edit and delete students (name, gender, email, contact number, birthdate) from pop-up forms.
- Assign a student to a building and room. The room is marked Occupied, and deleting the student sets the room back to Available.
- View and edit rooms (number, floor, type, capacity, status and items).
- All models (buildings, rooms, students, room assignments, payment types, payment methods, payments, maintenance requests and maintenance logs) are registered in the Django admin, where the records without a dashboard form can be managed.

## Built with

- Python and Django 5.2 (the project was generated with Django 5.1)
- MySQL, through `mysqlclient`
- HTML, CSS and plain JavaScript (`fetch` calls to JSON endpoints)
- Font Awesome icons from a CDN

## How to run it locally

1. Install Python 3 and MySQL.
2. Create a MySQL database named `dormitory_db` and a user named `dormitory_user` with access to it, then set the environment variables `DB_PASSWORD` (that user's password) and `DJANGO_SECRET_KEY` (any long random string) before starting the server.
3. Install the dependencies from `requirements.txt`:

   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

   On macOS or Linux, activate with `source venv/bin/activate`.
4. Create the tables and an admin account, then start the server:

   ```
   cd dormitory_management
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py runserver
   ```

5. Open http://127.0.0.1:8000/ for the dashboard and http://127.0.0.1:8000/admin/ for the admin.

There is no SQL file. The tables come from the migration in `dormitory/migrations/0001_initial.py`.

Run the tests with `python manage.py test dormitory` from the `dormitory_management` folder. Django creates a separate test database, so the MySQL user needs permission to create databases.

## Settings from the environment

The settings read these environment variables, so nothing secret or machine-specific lives in the code:

| Variable | Default | Use |
| --- | --- | --- |
| `DJANGO_SECRET_KEY` | A local-only placeholder | Any long random string. Set it anywhere other than your own machine. |
| `DJANGO_DEBUG` | `true` | Set to `false` to turn off debug pages outside local development. |
| `DJANGO_ALLOWED_HOSTS` | empty (only localhost works while debug is on) | Comma-separated host names the site answers to, such as `example.com,www.example.com`. Needed when `DJANGO_DEBUG` is `false`. |
| `DB_PASSWORD` | empty | Password of the MySQL user `dormitory_user`. |

## Project structure

- `requirements.txt`: Python dependencies
- `dormitory_management/manage.py`: Django command line entry point
- `dormitory_management/dormitory_management/`: settings and root URLs
- `dormitory_management/dormitory/`: the main app
  - `models.py`: data models
  - `views.py`, `urls.py`: dashboard and JSON endpoints under `api/`
  - `admin.py`: admin registrations
  - `tests.py`: tests for the JSON endpoints
  - `templates/dormitory/index.html`: dashboard page
  - `static/dormitory/`: CSS and JavaScript

## School project

This was built as a school project.
