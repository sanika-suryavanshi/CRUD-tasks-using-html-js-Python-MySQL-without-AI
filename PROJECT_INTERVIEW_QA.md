# Project-Specific Interview Questions and Answers

These questions and answers describe this CRUD project.

## 1. Describe this project.

This is a single-page CRUD application using HTML, CSS, JavaScript, FastAPI, Python, and MySQL. FastAPI provides REST endpoints and serves the frontend. JavaScript uses `fetch` to send JSON requests, and MySQL stores users.

## 2. Why did you choose FastAPI?

FastAPI provides:

- Automatic API documentation at `/docs`
- Async route support
- Pydantic request validation
- Type hints
- Clear HTTP status-code handling
- Lightweight deployment with Uvicorn

## 3. What happens when the application starts?

1. `app.py` loads `.env`.
2. FastAPI creates the application.
3. CORS middleware is registered.
4. Static files are mounted at `/static`.
5. Routes and the 404 handler are registered.
6. Uvicorn starts and listens for HTTP requests.

## 4. How does the frontend communicate with the backend?

The frontend calls endpoints using `fetch`. It sends JSON for create/update requests and reads JSON responses.

```javascript
const response = await fetch("/api/users", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({
    firstName: "Sanika",
    lastName: "Suryavanshi",
    emailId: "sanika@example.com",
    password: "Password123"
  })
});
```

## 5. How is the frontend served?

FastAPI mounts `static/` at `/static`, and the `/` route returns `static/index.html` using `FileResponse`.

```python
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "static" / "index.html")
```

## 6. What is CRUD?

- **Create:** insert a user
- **Read:** retrieve all users or one user
- **Update:** modify an existing user
- **Delete:** remove a user

This project maps those operations to REST endpoints.

## 7. Explain the API routes.

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/api/users` | Return all users |
| `GET` | `/api/users/{id}` | Return one user |
| `POST` | `/api/users` | Create a user |
| `PUT` | `/api/users/{id}` | Update a user |
| `DELETE` | `/api/users/{id}` | Delete a user |

## 8. How are request fields validated?

Pydantic models define field requirements:

```python
class UserInput(BaseModel):
    firstName: str = Field(min_length=2, max_length=50)
    lastName: str = Field(min_length=2, max_length=50)
    emailId: EmailStr
    password: str = Field(min_length=8, max_length=72)
```

FastAPI validates data before executing the route. Invalid requests normally receive HTTP 422.

## 9. How is MySQL connected?

The application reads database settings from environment variables and passes them to `mysql.connector.connect`.

```python
def connect_database():
    return mysql.connector.connect(**database_config())
```

The connection and cursor are closed using context-management helpers in the routes.

## 10. How are SQL injection risks reduced?

The application uses parameterized queries:

```python
cursor.execute(
    "SELECT id, firstName, lastName, emailId FROM users WHERE id = %s",
    (user_id,),
)
```

The database driver treats the supplied value as data, not executable SQL.

## 11. Why is password hashing used?

The application does not store the plain-text password. It creates a random salt and derives a PBKDF2-HMAC-SHA256 hash.

```python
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

The stored format includes the algorithm, salt, and digest.

## 12. How are database errors handled?

The routes catch `mysql.connector.Error` and return HTTP 500 details. Duplicate-email violations are caught separately and return HTTP 409.

```python
except mysql.connector.IntegrityError:
    raise HTTPException(status_code=409, detail="Email already exists")
except mysql.connector.Error as error:
    raise HTTPException(status_code=500, detail=f"Database error: {error}")
```

## 13. How are HTTP status codes used?

- `201` means a user was created.
- `404` means a user or URL was not found.
- `409` means the email already exists.
- `422` means request validation failed.
- `500` means a database/server error occurred.

## 14. What is CORS and why is middleware used?

CORS controls whether a browser at another origin may call the API. This project enables CORS middleware with permissive settings so the frontend can call the API. Production should restrict `allow_origins` to trusted origins.

## 15. What happens during create?

1. FastAPI validates `UserInput`.
2. The route opens a MySQL connection.
3. The password is hashed.
4. A parameterized `INSERT` runs.
5. The transaction is committed.
6. The new ID is returned.

## 16. What happens during update?

1. FastAPI validates `UserUpdate`.
2. The route checks for the user ID.
3. The route updates fields.
4. If a password is supplied, it hashes the new password.
5. The route commits the transaction.

## 17. What happens during delete?

The route executes `DELETE WHERE id = %s`, checks `cursor.rowcount`, commits, and returns success or 404.

## 18. What are the schema constraints?

- `id`: unsigned integer, auto-increment, primary key
- `firstName`: required, up to 50 characters
- `lastName`: required, up to 50 characters
- `emailId`: required, up to 120 characters, unique
- `password`: required in the table, up to 255 characters

The Pydantic create model additionally requires passwords with at least eight characters.

## 19. How is XSS risk reduced in the frontend?

Dynamic database values are passed through `escapeHtml` before being inserted into the table.

```javascript
function escapeHtml(value) {
  const element = document.createElement("div");
  element.textContent = value;
  return element.innerHTML;
}
```

This is important because user-entered values should not be interpreted as HTML.

## 20. What is the difference between `GET /api/users` and `GET /api/users/{id}`?

The collection endpoint returns all users. The item endpoint includes an ID and returns one matching user.

## 21. Why should `.env` not be committed?

It can contain database passwords and other secrets. The repository should commit `.env.example`, not `.env`.

## 22. How would you improve this project?

- Add authentication and authorization
- Store password hashes using an established authentication library
- Add login/logout and protected routes
- Add automated tests
- Add database migrations
- Add connection pooling
- Restrict CORS origins
- Use HTTPS
- Add structured logging
- Deploy behind a production server/reverse proxy
- Add CI/CD
- Replace permissive error details with safer production responses

## 23. How would you test this project?

Test levels could include:

- Pydantic model validation tests
- Route tests using FastAPI's test client
- Database integration tests
- Frontend JavaScript tests
- Manual CRUD tests in the browser
- Negative tests for duplicate emails, missing fields, invalid IDs, and invalid emails

Example:

```python
from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_read_users():
    response = client.get("/api/users")
    assert response.status_code == 200
    assert response.json()["success"] is True
```

## 24. How would you run this project from a fresh machine?

1. Install Python and MySQL.
2. Clone the repository.
3. Create and activate a virtual environment.
4. Install `requirements.txt`.
5. Run `database.sql`.
6. Copy `.env.example` to `.env`.
7. Set database credentials.
8. Start Uvicorn.
9. Open the application and `/docs`.
