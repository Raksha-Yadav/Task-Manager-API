# Task Manager API

A RESTful task management backend built with **Django**, **Django REST Framework**, and **PostgreSQL 17**.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework (DRF)
- **Database:** PostgreSQL 17 (`psycopg2-binary`)

## Local Setup
```bash
git clone https://github.com/Raksha-Yadav/Task_Manager_API.git
cd Task_Manager_API
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```