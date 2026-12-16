# Class Assignment Help Redesign (Django starter)

This is a Django starter implementation based on the folder requirements shared in chat.
The original DOCX was not available, so this project implements only a reasonable starter
workflow: public home page, enquiry submission, login, learner dashboard, and staff-only
admin dashboard. It does not claim to implement requirements that have not been supplied.

## Requirements
- Python 3.10 or newer
- pip

## Windows PowerShell setup
```powershell
cd path\to\class_assignment_help_django
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

If PowerShell blocks activation for this terminal, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Main routes
- `/` public home page
- `/enquiries/new/` public enquiry form
- `/accounts/login/` login
- `/accounts/logout/` logout (POST form)
- `/learners/` login-required learner dashboard
- `/admin-panel/` staff-only dashboard
- `/django-admin/` Django's built-in administration
- `/api/health/` health check JSON
- `/api/auth/me/` authenticated user's basic profile JSON
- `/api/enquiries/` POST a new enquiry (JSON)

## Admin setup
Create a superuser with `python manage.py createsuperuser`, then sign in at
`/django-admin/`. Use Django admin to review enquiries.

## Important scope note
The client DOCX, approved UI, exact data fields, role permissions, and API contract were
not provided. Confirm these before building production workflows. The API packages here
are Django apps in the same project, not a separately deployed service.
