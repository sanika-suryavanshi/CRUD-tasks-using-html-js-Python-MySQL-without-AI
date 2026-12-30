# CRUD Python Users

A responsive, single-page CRUD application built with HTML, CSS, JavaScript, FastAPI, Python, and MySQL.

The FastAPI server serves both the API and the frontend. Users can create, read, update, and delete records without changing pages.

## Features

- Responsive HTML/CSS frontend
- Create, list, edit, and delete users
- REST API documented automatically by FastAPI
- Pydantic request validation
- Email validation
- Password hashing with PBKDF2-HMAC-SHA256
- Parameterized SQL queries
- MySQL database integration
- Environment-based database configuration
- Static frontend served by the same application

## Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, FastAPI, Uvicorn |
| Validation | Pydantic, email-validator |
| Database | MySQL or MariaDB |
| Database driver | mysql-connector-python |
| Configuration | python-dotenv |

## Project structure

```text
CRUD-tasks-using-html-js-Python-MySQL-without-AI/
|-- app.py                  # FastAPI application, routes, validation, and database operations
|-- database.sql            # Database and users table creation script
|-- requirements.txt        # Python dependencies
|-- .env.example            # Example database environment variables
|-- README.md               # Installation and implementation guide
|-- PROJECT_INTERVIEW_QA.md # Interview questions about this project
|-- PYTHON_FULLSTACK_INTERVIEW_QA.md
|                             # Common Python full-stack interview questions
`-- static/
    |-- index.html          # Application markup
    |-- styles.css          # Responsive styling
    `-- app.js              # Frontend API calls and CRUD interactions
```

## Prerequisites

Install or have available:

- Python 3.10 or newer
- MySQL Server 8.0 or MariaDB 10.5+
- `pip`
- A terminal/PowerShell
- Git (optional)
- MySQL Workbench or the MySQL command-line client (optional)

Verify Python:

```powershell
python --version
python -m pip --version
```

Verify MySQL:

```powershell
mysql --version
```

## 1. Download or clone the project

Using Git:

```powershell
git clone <repository-url>
cd CRUD-tasks-using-html-js-Python-MySQL-without-AI
```

If the project is already downloaded, open PowerShell in the project root.

## 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow scripts for the current user:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\.venv\Scripts\Activate.ps1
```

Alternatively, call the virtual environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Install dependencies

With the virtual environment activated:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`requirements.txt` contains:

```text
fastapi==0.115.6
uvicorn==0.34.0
mysql-connector-python==9.1.0
python-dotenv==1.0.1
email-validator==2.2.0
```

To confirm that the most important packages are installed:

```powershell
python -m pip show fastapi uvicorn mysql-connector-python python-dotenv email-validator
```

## 4. Configure MySQL

Start MySQL, sign in, and run `database.sql`, or execute:

```sql
CREATE DATABASE IF NOT EXISTS crudpython;

USE crudpython;

CREATE TABLE IF NOT EXISTS users (
    id INT UNSIGNED NOT NULL AUTO_INCREMENT,
    firstName VARCHAR(50) NOT NULL,
    lastName VARCHAR(50) NOT NULL,
    emailId VARCHAR(120) NOT NULL,
    password VARCHAR(255) NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY unique_email (emailId)
);
```

Using the MySQL command line:

```powershell
mysql -u root -p < database.sql
```

Using MySQL Workbench:

1. Open `database.sql`.
2. Select all SQL.
3. Execute the script.
4. Confirm that the `crudpython` database and `users` table exist.

## 5. Configure environment variables

Create `.env` from the example:

```powershell
Copy-Item .env.example .env
```

Edit `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=crudpython
```

Use the MySQL credentials configured on your machine. Do not commit `.env` or real passwords.

## 6. Run the application

From the project root:

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

The `--reload` option restarts Uvicorn when Python files change and is useful during development.

Open:

- Application: http://127.0.0.1:8000
- Swagger API documentation: http://127.0.0.1:8000/docs

Stop the server with `Ctrl+C`.

For production-style execution without reload:

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

## API usage

| Operation | Method | Endpoint |
|---|---|---|
| Read all users | `GET` | `/api/users` |
| Read one user | `GET` | `/api/users/{id}` |
| Create user | `POST` | `/api/users` |
| Update user | `PUT` | `/api/users/{id}` |
| Delete user | `DELETE` | `/api/users/{id}` |

### Create user example

PowerShell:

```powershell
$body = @{
    firstName = "Sanika"
    lastName  = "Suryavanshi"
    emailId   = "sanika@example.com"
    password  = "Password123"
} | ConvertTo-Json

Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users" `
  -Method Post `
  -ContentType "application/json" `
  -Body $body
```

JSON request:

```json
{
  "firstName": "Sanika",
  "lastName": "Suryavanshi",
  "emailId": "sanika@example.com",
  "password": "Password123"
}
```

Example response:

```json
{
  "success": true,
  "message": "User created successfully",
  "data": {
    "id": 1
  }
}
```

### List users example

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/users" -Method Get
```

### Update user example

Passwords are optional during update. If `password` is omitted or empty, the existing password hash remains unchanged.

```powershell
$body = @{
    firstName = "Sanika"
    lastName  = "Suryavanshi"
    emailId   = "sanika.updated@example.com"
} | ConvertTo-Json

Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users/1" `
  -Method Put `
  -ContentType "application/json" `
  -Body $body
```

### Delete user example

```powershell
Invoke-RestMethod `
  -Uri "http://127.0.0.1:8000/api/users/1" `
  -Method Delete
```

## Implementation overview

### FastAPI application

`app.py` creates the FastAPI application and defines request models, database helpers, routes, CORS middleware, static-file mounting, and a custom 404 response.

Example:

```python
from fastapi import FastAPI

app = FastAPI(title="CRUD Python API")

@app.get("/api/users")
async def get_users():
    return {"success": True, "data": []}
```

### Request validation

Pydantic validates request bodies before route code runs:

```python
from pydantic import BaseModel, EmailStr, Field

class UserInput(BaseModel):
    firstName: str = Field(min_length=2, max_length=50)
    lastName: str = Field(min_length=2, max_length=50)
    emailId: EmailStr
    password: str = Field(min_length=8, max_length=72)
```

Validation failures are returned as HTTP 422 responses.

### Database configuration

The database credentials come from `.env`:

```python
import os

database_config = {
    "host": os.getenv("DB_HOST", "localhost"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "crudpython"),
}
```

### Parameterized SQL

SQL values are passed separately from the statement:

```python
cursor.execute(
    "SELECT id, firstName, lastName, emailId FROM users WHERE id = %s",
    (user_id,),
)
```

This avoids directly concatenating untrusted values into SQL.

### Password hashing

The application generates a random salt and derives a hash using PBKDF2-HMAC-SHA256:

```python
import hashlib
import secrets

def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        120000,
    )
    return f"pbkdf2_sha256:{salt}:{digest.hex()}"
```

For a production authentication system, consider a maintained password-hashing library or framework and add secure verification and login/session/JWT handling.

### Frontend API call

The frontend uses `fetch` to communicate with FastAPI:

```javascript
async function api(url, options = {}) {
  const response = await fetch(url, options);
  const data = await response.json();

  if (!response.ok) {
    throw new Error(data.detail || data.message || "Request failed");
  }

  return data;
}

await api("/api/users");
```

When `index.html` is opened directly with `file://`, `static/app.js` uses `http://127.0.0.1:8000` as `apiBase`.

### Static files and routing

FastAPI serves the frontend and static assets:

```python
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def home():
    return FileResponse("static/index.html")
```

## Testing the setup

1. Start Uvicorn.
2. Open http://127.0.0.1:8000.
3. Create a user.
4. Confirm the new user appears in the table.
5. Edit the user.
6. Delete the user.
7. Open http://127.0.0.1:8000/docs and test the API endpoints.

Common HTTP results:

- `200 OK`: read or update/delete succeeded
- `201 Created`: user was created
- `404 Not Found`: user or URL does not exist
- `409 Conflict`: email already exists
- `422 Unprocessable Entity`: request validation failed
- `500 Internal Server Error`: database or server error occurred

## Troubleshooting

### `ModuleNotFoundError: No module named 'mysql'`

Install dependencies into the same Python interpreter used to run Uvicorn:

```powershell
python -m pip install -r requirements.txt
python -c "import mysql.connector; print('mysql connector ok')"
```

If using a virtual environment, activate it before running Uvicorn or use:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app:app --reload
```

### `ModuleNotFoundError: No module named 'dotenv'`

```powershell
python -m pip install python-dotenv==1.0.1
```

### `Access denied for user`

- Confirm `DB_USER` and `DB_PASSWORD`.
- Confirm MySQL is running.
- Test the credentials using MySQL Workbench or the MySQL CLI.

### `Unknown database 'crudpython'`

Run `database.sql` or create the database:

```sql
CREATE DATABASE crudpython;
```

### `Table 'crudpython.users' doesn't exist`

Run the `users` table statement from `database.sql`.

### Port 8000 is already in use

Run on another port:

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8001 --reload
```

For a stale Uvicorn process, stop only the matching process using Task Manager or PowerShell:

```powershell
Get-CimInstance Win32_Process |
  Where-Object CommandLine -Match 'uvicorn.*8000' |
  Select-Object ProcessId, CommandLine
```

### CORS or browser API errors

- Confirm Uvicorn is running.
- Confirm the API URL is correct.
- Open the application at http://127.0.0.1:8000 rather than a different origin.
- Check browser Developer Tools (`F12`) for the exact request and response.

## Security notes

This project demonstrates CRUD behavior. Before production use, add or review:

- Authentication and authorization
- Secure password verification and login
- HTTPS
- Restricted CORS origins
- Secure environment and secret management
- Database connection pooling
- Rate limiting
- CSRF protection where applicable
- Logging and monitoring
- Input and output security reviews
- Regular dependency updates

## Interview guides

- [Project-specific interview questions and answers](PROJECT_INTERVIEW_QA.md)
- [Common Python full-stack interview questions](PYTHON_FULLSTACK_INTERVIEW_QA.md)
