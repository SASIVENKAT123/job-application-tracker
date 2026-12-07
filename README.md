
# Job Application Tracker API

A RESTful backend application built using Django and Django REST Framework to manage job applications.

## Features
- Create, retrieve, update and delete job applications
- Search applications by company, role, location and notes
- Filter applications by status
- Validate application data using DRF serializers
- Manage applications through Django Admin
- Automated API tests

## Tech Stack
- Python
- Django
- Django REST Framework
- SQLite (development database)

## Setup

1. Clone the repository

2. Create and activate a virtual environment

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Apply migrations

```bash
python manage.py migrate
```

5. Start the server

```bash
python manage.py runserver
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/jobs/ | List applications |
| POST | /api/jobs/ | Create application |
| GET | /api/jobs/{id}/ | Retrieve application |
| PUT | /api/jobs/{id}/ | Full update |
| PATCH | /api/jobs/{id}/ | Partial update |
| DELETE | /api/jobs/{id}/ | Delete application |

## Search and Filtering

- `/api/jobs/?status=APPLIED`
- `/api/jobs/?search=google`
- `/api/jobs/?status=INTERVIEW&search=backend`

## Run Tests

```bash
python manage.py test
```

## Admin

Access Django Admin at `/admin/`.
