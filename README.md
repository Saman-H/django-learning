# Django Learning

A hands-on project for learning Django and developing practical backend development skills with Python.

This repository documents my progress in learning Django, building web applications, working with templates, and understanding the structure of a Django project.

## Technologies

- Python
- Django
- HTML
- CSS
- JavaScript
- Bootstrap
- Git
- GitHub

## Project Structure

```text
django-learning/
│
├── mysite/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── website/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── templates/
│   ├── base.html
│   ├── website/
│   │   ├── index.html
│   │   ├── about.html
│   │   ├── contact.html
│   │   └── elements.html
│   │
│   └── blog/
│       ├── blog-home.html
│       └── blog-single.html
│
├── statics/
│   ├── css/
│   ├── fonts/
│   ├── img/
│   ├── js/
│   └── scss/
│
├── manage.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features & Learning Progress

- [x] Created the initial Django project.
- [x] Set up a Python virtual environment.
- [x] Installed Django.
- [x] Created and configured the first Django application.
- [x] Implemented views and URL routing.
- [x] Created HTML templates.
- [x] Integrated a Bootstrap-based website template.
- [x] Organized static assets (CSS, JavaScript, images, fonts, and SCSS).
- [x] Implemented template inheritance using `base.html`.
- [x] Configured named URLs and application namespaces.
- [ ] Learn more Django Template Language (DTL).
- [ ] Build dynamic pages.
- [ ] Work with Django Models and databases.
- [ ] Implement CRUD operations.
- [ ] Learn Django Forms.
- [ ] Build authentication and user management.

## Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/Saman-H/django-learning.git
```

2. Navigate to the project directory:

```bash
cd django-learning
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

**Windows:**

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run database migrations:

```bash
python manage.py migrate
```

7. Start the development server:

```bash
python manage.py runserver
```

8. Open the following address in your browser:

```text
http://127.0.0.1:8000/
```

## Purpose

The main purpose of this repository is to practice Django development, understand backend concepts, and gradually build functional web applications while documenting the learning process.

This project is continuously being developed and updated as I learn new concepts and technologies.