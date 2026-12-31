# Django Learning

A hands-on project for learning Django and developing practical backend development skills with Python.

This repository documents my progress in learning Django, building web applications, working with templates, managing databases, and implementing dynamic functionality using Django's ORM and Template Language.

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
├── blog/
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
- [x] Created and configured Django applications (`website` and `blog`).
- [x] Implemented views and URL routing.
- [x] Created HTML templates.
- [x] Integrated a Bootstrap-based website template.
- [x] Organized static assets (CSS, JavaScript, images, fonts, and SCSS).
- [x] Implemented template inheritance using `base.html`.
- [x] Configured named URLs and application namespaces.
- [x] Created a separate Blog application with dedicated URL routing.
- [x] Implemented Django models for blog posts and contact messages.
- [x] Configured model fields, metadata, ordering, and string representations.
- [x] Registered models in Django Admin.
- [x] Customized Django Admin list displays, search fields, and date hierarchy.
- [x] Retrieved published blog posts from the database using Django ORM.
- [x] Displayed database records dynamically using Django Template Language (DTL).
- [x] Used template variables and loops to render blog post information.
- [x] Implemented dynamic blog detail pages using post IDs.
- [x] Used `get_object_or_404` to retrieve individual blog posts.
- [x] Configured dynamic URL patterns with integer parameters.
- [x] Updated Django Admin to display post status and publication dates.
- [x] Added author relationships to blog posts using Django ForeignKey.
- [x] Configured author filtering in Django Admin.
- [x] Displayed the author's username dynamically on blog post pages.
- [x] Restricted blog detail pages to published posts only.
- [x] Created a Category model for organizing blog posts.
- [x] Implemented ManyToMany relationships between posts and categories.
- [x] Added image upload support for blog posts using ImageField.
- [x] Configured a default image for blog posts.
- [x] Displayed dynamic post images in blog templates.
- [ ] Explore more Django Template Language (DTL) features.
- [ ] Implement CRUD operations.
- [ ] Learn Django Forms.
- [ ] Build authentication and user management.

## Models & Django Admin

The project currently includes the following models:

**Blog App**

- `Post`: Stores blog post information, including title, content, view count, publication status, author, and timestamps.
- Configured model ordering to display the newest posts first.
- Customized Django Admin with list displays, search functionality, and date hierarchy.
- Added status, author, and publication date to the admin list display.
- Added author filtering to Django Admin.
- Added image upload support with a default image for blog posts.

- `Category`: Stores blog post categories.
- Implemented a ManyToMany relationship between posts and categories.
- Registered the Category model in Django Admin.

**Website App**

- `Contact`: Stores contact form submissions, including name, email, subject, message, and timestamps.
- Configured model ordering and string representation.
- Added Django Admin configuration for managing contact messages.

## Dynamic Blog Functionality

The Blog application retrieves content directly from the database using Django ORM.

Implemented features include:

- Fetching published posts from the database.
- Dynamically displaying blog posts using Django Template Language (DTL).
- Using template loops and variables to render post information.
- Creating individual blog detail pages based on post IDs.
- Using `get_object_or_404` to retrieve specific posts.
- Configuring dynamic URL patterns for individual blog posts.
- Displaying the author's username dynamically on blog post pages.
- Restricting access to unpublished posts on individual blog detail pages.
- Dynamically displaying uploaded post images using Django templates.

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