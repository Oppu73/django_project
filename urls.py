# Bus Route Management System

A Django CRUD application created to match the supplied practical question paper.

## Features
- Home page with Add Bus and View Buses links
- Bus model: bus_number, route, driver_name, capacity
- Add, list, edit and delete bus records
- CSS styling and JavaScript form validation
- SQLite database (created automatically after migrations)

## Requirements
- Python 3.10 or newer
- pip

## Run the project

Open a terminal in this folder and run:

### Windows
```bash
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
py manage.py makemigrations buses
py manage.py migrate
py manage.py runserver
```

### Ubuntu / macOS
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations buses
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Project structure
```text
Bus_Route_Management_System/
├── busproject/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── buses/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│   ├── static/buses/
│   │   ├── css/style.css
│   │   └── js/validation.js
│   ├── templates/buses/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── bus_form.html
│   │   ├── bus_list.html
│   │   └── bus_confirm_delete.html
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── db.sqlite3 (created after migrate)
├── manage.py
└── requirements.txt
```

## Notes
- The question paper specifies `capacity` as a `CharField`; this project follows that requirement.
- The delete action uses a confirmation page and a POST request to avoid accidental deletion.
- The project uses Django's built-in CSRF protection.
