# IT Ticket Tracker - Python/Django

A lightweight internal IT ticket tracking application built with **Python, Django, SQLite, and Bootstrap**.

This project demonstrates how an IT professional can build a practical internal application for managing employee support requests, tracking issue status, and organizing technical workflows.

## Project Purpose

This application was created as a portfolio project for internal applications development roles. It reflects common help desk and IT support workflows such as creating support tickets, tracking ticket status, assigning priority levels, updating ticket details, and viewing ticket counts by status.

## Features

- Create, view, update, and delete IT support tickets
- Dashboard with open, in-progress, resolved, closed, and total ticket counts
- Search and filter tickets by status and priority
- Ticket fields for requester, category, priority, status, assignee, and description
- SQLite database for easy local setup
- Bootstrap-based responsive user interface
- Django admin enabled for backend management

## Tech Stack

- Python
- Django
- SQLite
- Bootstrap
- HTML/CSS

## How to Run Locally

1. Clone the repository:

```bash
git clone https://github.com/KelvinKipchirchir/it-ticket-tracker-django.git
cd it-ticket-tracker-django
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

For Mac/Linux:

```bash
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Create an admin user:

```bash
python manage.py createsuperuser
```

6. Start the development server:

```bash
python manage.py runserver
```

7. Open the app:

```text
http://127.0.0.1:8000/
```

## Portfolio Value

This project demonstrates practical internal application development skills, including Django CRUD application development, database-backed workflow tracking, IT support process understanding, user-focused internal tools, clean documentation, and technical organization.

## Future Improvements

- User authentication for requesters and IT staff
- Email notifications when ticket status changes
- File attachments for screenshots/logs
- SLA tracking
- Role-based permissions
- Export tickets to CSV
- API endpoints for integration with other tools

## Author

Kelvin Kipchirchir  
GitHub: [KelvinKipchirchir](https://github.com/KelvinKipchirchir)
