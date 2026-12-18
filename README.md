# Online Course Assessment App

A Django starter project implementing course details, lessons, mock exams, questions,
choices, submissions, admin configuration, and exam result evaluation.

## Run locally

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/.

The demo command creates a sample course and mock exam. Use the sample course page
to attempt the exam and generate a successful result page for the assignment screenshot.
