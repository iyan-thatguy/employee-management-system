
## Project Links

- **Live Demo:** https://employee-management-system-ouq7.onrender.com/
- **GitHub Repository:** https://github.com/iyan-thatguy/employee-management-system
- **API Documentation:** https://employee-management-system-ouq7.onrender.com/docs

## Application Preview

![Employee Management System Dashboard](screenshots/Dashboard.png)


# Employee Management System

A full-stack Employee Management System built using Python, FastAPI, SQLite, HTML, CSS, and JavaScript.

The application provides a web-based dashboard to manage employee records through RESTful APIs.

## Features

- Add new employees
- View all employee records
- Search employees
- Update employee details
- Delete employee records
- Input validation using Pydantic
- SQLite database integration
- REST API error handling
- Automated testing using pytest
- Interactive web dashboard

## Tech Stack

- **Backend:** Python, FastAPI
- **Database:** SQLite
- **Validation:** Pydantic
- **Frontend:** HTML, CSS, JavaScript
- **Templating:** Jinja2
- **Testing:** pytest

## Project Structure

```text
EmployeeManagementSystem/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── schemas.py
│   └── models.py
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
├── tests/
│   ├── conftest.py
│   └── test_main.py
│
├── README.md
└── requirements.txt
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate to the project directory:

```bash
cd EmployeeManagementSystem
```

3. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

4. Start the application:

```bash
py -m uvicorn app.main:app --reload
```

5. Open the dashboard:

```text
http://127.0.0.1:8000/
```

## API Documentation

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

| Method | Endpoint | Description |
|---|---|---|
| GET | `/employees` | View all employees |
| POST | `/employees` | Add employee |
| GET | `/employees/{emp_id}` | Search employee |
| PUT | `/employees/{emp_id}` | Update employee |
| DELETE | `/employees/{emp_id}` | Delete employee |

## Running Tests

```bash
py -m pytest -v
```
## Upcoming Improvements

- Add advanced employee search and filtering.

## Future Improvements

- Cloud deployment
- User authentication and authorization
- Improved dashboard analytics
- Pagination and advanced search

## Author

Md Iyan
