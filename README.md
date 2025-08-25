# Django Blog Project

A simple blog web application built with Django, following Corey Schafer’s Django tutorial series. This project demonstrates key Django concepts such as models, views, templates, user authentication, and more.

## Features

- User registration and login/logout
- Create, update, and delete posts (for authenticated users)
- Class-based views and pagination
- User-specific post feeds
- Responsive design using Bootstrap

## Getting Started

Follow the steps below to set up the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/your-username/django-blog.git
cd django-blog
```

### 2. Create and activate a virtual environment

bash
```python -m venv venv
source venv/bin/activate   # macOS/Linux
.\venv\Scripts\activate  # Windows
```

### 3. Install dependencies

bash
```
pip install -r requirements.txt
```

### 4. Apply migrations

bash
```
python manage.py migrate
```

### 5. Create a superuser (admin)

bash
```
python manage.py createsuperuser
```

### 6. Run the development server

bash
```
python manage.py runserver
```
Go to http://127.0.0.1:8000/ in your browser to view the app.


## Credits:  
This project is based on the Django series by Corey Schafer.
