# 📝 Django Todo App

A simple Todo application built with Django. This was my first Django project, built while learning Django from scratch.

## Features

- Add new todos
- Mark todos as complete
- Delete todos

## Tech Stack

- Python 3
- Django
- SQLite (default Django database)
- HTML & CSS

## Setup Instructions

1. **Clone the repository**

```
git clone <your-repo-url>
cd todo_project
```

2. **Create a virtual environment**

```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**

```
pip install -r requirements.txt
```

4. **Run migrations**

```
python manage.py migrate
```

5. **Start the server**

```
python manage.py runserver
```

6. Open your browser and go to `http://127.0.0.1:8000`

## Project Structure

todo_project/
├── mysite/          # Project settings
│   ├── settings.py
│   └── urls.py
├── todos/           # Todo app
│   ├── models.py    # Todo database model
│   ├── views.py     # App logic
│   ├── urls.py      # App URLs
│   └── templates/   # HTML templates
├── manage.py
└── README.md
