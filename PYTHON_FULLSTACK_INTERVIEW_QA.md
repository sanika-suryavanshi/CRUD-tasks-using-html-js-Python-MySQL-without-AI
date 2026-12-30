# Common Python Full-Stack Interview Questions and Answers

This guide covers commonly asked Python full-stack interview topics. Answers should be adapted to the candidate's experience.

## Python fundamentals

### 1. What are Python decorators?

A decorator is a callable that wraps another callable to add behavior without modifying the original function's source.

```python
def log_call(function):
    def wrapper(*args, **kwargs):
        print(f"Calling {function.__name__}")
        return function(*args, **kwargs)
    return wrapper

@log_call
def add(a, b):
    return a + b
```

FastAPI uses decorators such as `@app.get("/")`.

### 2. What is the difference between a list and a tuple?

- A list is mutable.
- A tuple is immutable.
- Lists are commonly used for collections that change.
- Tuples are commonly used for fixed records or keys.

```python
items = [1, 2]
items.append(3)

point = (10, 20)
```

### 3. What is the difference between `==` and `is`?

- `==` compares values.
- `is` compares object identity.

```python
a = [1, 2]
b = [1, 2]
print(a == b)  # True
print(a is b)  # False
```

### 4. What are `*args` and `**kwargs`?

`*args` collects positional arguments; `**kwargs` collects keyword arguments.

```python
def example(*args, **kwargs):
    print(args)
    print(kwargs)

example(1, 2, name="Sanika")
```

### 5. What is a generator?

A generator produces values lazily using `yield`, so values are requested as needed.

```python
def count_up(limit):
    for number in range(limit):
        yield number

for value in count_up(3):
    print(value)
```

### 6. What is a context manager?

A context manager manages setup and cleanup with `with`.

```python
with open("data.txt", "r", encoding="utf-8") as file:
    contents = file.read()
```

Files are closed automatically.

### 7. What is a lambda?

A lambda is a small anonymous function:

```python
square = lambda value: value * value
```

For complex logic, named functions are usually clearer.

### 8. What are Python exceptions?

Exceptions represent errors that can be caught and handled.

```python
try:
    value = int("not-a-number")
except ValueError:
    print("Invalid number")
```

### 9. What is a virtual environment?

A virtual environment isolates a project's Python interpreter and packages from other projects.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### 10. What is PEP 8?

PEP 8 is Python's commonly followed style guide for indentation, naming, line spacing, imports, and readability.

## FastAPI and backend

### 11. What is FastAPI?

FastAPI is a Python web framework for building APIs. It uses type hints and Pydantic and provides automatic OpenAPI documentation.

### 12. What is Uvicorn?

Uvicorn is an ASGI server that runs FastAPI applications.

```powershell
python -m uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

### 13. What is ASGI?

ASGI is an asynchronous server interface for Python web applications and supports HTTP and WebSocket communication.

### 14. What is Pydantic?

Pydantic defines data models and validates/coerces values.

```python
from pydantic import BaseModel, Field

class User(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=18)
```

### 15. What is dependency injection?

Dependency injection gives a route reusable dependencies such as database sessions or authentication functions.

```python
from fastapi import Depends

def get_api_key():
    return "configured-key"

@app.get("/items")
def items(key: str = Depends(get_api_key)):
    return {"key": key}
```

### 16. What is the difference between sync and async routes?

Async routes use `async def` and can await I/O. Sync routes are run in a threadpool by FastAPI in many cases. Do not mark code async unless it actually awaits asynchronous operations.

### 17. What are HTTP status codes?

Common examples:

- `200`: success
- `201`: resource created
- `400`: bad request
- `401`: authentication required
- `403`: authenticated but forbidden
- `404`: resource not found
- `409`: conflict
- `422`: validation error
- `500`: server error

### 18. What is middleware?

Middleware wraps requests and responses and can add behavior such as CORS, logging, authentication, or compression.

### 19. What is CORS?

CORS is browser security policy behavior that controls cross-origin API requests. Backend headers indicate which origins, methods, and headers are allowed.

### 20. What is REST?

REST is an architectural style using resources and HTTP methods. Typical operations use `GET`, `POST`, `PUT/PATCH`, and `DELETE`.

## Databases

### 21. What is MySQL?

MySQL is a relational database that stores data in tables with rows and columns.

### 22. What is a primary key?

A primary key uniquely identifies each table row. It should not be null and should be unique.

### 23. What is a foreign key?

A foreign key refers to a primary key in another table and helps enforce relationships.

### 24. What is normalization?

Normalization organizes tables to reduce duplication and improve consistency. Higher normal forms reduce update anomalies but may require joins.

### 25. What is an index?

An index improves lookup performance at the cost of storage and slower writes. Indexes should match common query patterns.

### 26. What is a SQL transaction?

A transaction groups changes so they are committed together or rolled back after failure.

```python
database.commit()
```

### 27. What is SQL injection?

SQL injection occurs when attacker-controlled text becomes executable SQL. Use parameterized queries or a safe ORM.

```python
cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))
```

### 28. What is the difference between `WHERE` and `HAVING`?

- `WHERE` filters rows before grouping.
- `HAVING` filters grouped results after aggregation.

### 29. What is the difference between `INNER JOIN` and `LEFT JOIN`?

- `INNER JOIN` returns matching rows from both tables.
- `LEFT JOIN` returns every left-table row and matching right-table rows, using null for missing matches.

### 30. What is connection pooling?

Connection pooling maintains reusable database connections rather than creating and closing a connection for every request.

## Frontend

### 31. What is the DOM?

The DOM is the browser's object representation of an HTML document. JavaScript can read and modify it.

### 32. What is `fetch`?

`fetch` sends network requests and returns a Promise.

```javascript
const response = await fetch("/api/users");
const data = await response.json();
```

### 33. What is an asynchronous Promise?

A Promise represents a future completion or failure of asynchronous work.

### 34. What is event delegation?

Event delegation handles events on a parent element for child elements.

```javascript
usersElement.addEventListener("click", (event) => {
  const button = event.target.closest(".delete");
  if (button) {
    console.log(button.dataset.id);
  }
});
```

### 35. What is the difference between `let`, `const`, and `var`?

- `const` is block-scoped and cannot be reassigned.
- `let` is block-scoped and can be reassigned.
- `var` is function/global-scoped and has older, sometimes surprising behavior.

### 36. What is the difference between HTTP GET and POST?

- `GET` is commonly used to retrieve data and should not create or modify server state.
- `POST` submits data to create or process a resource.

### 37. What is JSON?

JSON is a text format for structured data with objects, arrays, strings, numbers, booleans, and null.

```json
{
  "name": "Sanika",
  "active": true
}
```

## Security

### 38. How should passwords be stored?

Store a salted, slow one-way password hash, never plain text. Use a maintained password hashing library or framework and appropriate parameters.

### 39. What is authentication?

Authentication proves who a user is.

### 40. What is authorization?

Authorization determines what an authenticated identity is allowed to do.

### 41. What is HTTPS?

HTTPS encrypts HTTP traffic in transit using TLS.

### 42. What is XSS?

Cross-site scripting injects malicious script into a page. Reduce it by escaping output, using safe DOM APIs, validating input, and applying content security policies.

### 43. What is CSRF?

Cross-site request forgery tricks a browser into sending unintended authenticated requests. Defenses can include CSRF tokens, SameSite cookies, and origin validation.

### 44. What is a JWT?

A JWT is a compact token format commonly used for claims and authentication. A token must be validated and should have appropriate expiry and signing/security controls.

## Testing and software engineering

### 45. What is unit testing?

Unit testing verifies a small isolated behavior.

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

### 46. What is integration testing?

Integration testing verifies that components work together, such as an API route and database.

### 47. What is a mock?

A mock replaces a dependency with a controlled stand-in during a test.

### 48. What is CI/CD?

- **CI:** continuously integrate and test code changes.
- **CD:** continuously deliver or deploy approved changes.

### 49. What is Git?

Git is a distributed version-control system. Common commands include `git add`, `git commit`, `git push`, `git pull`, and `git status`.

### 50. What is MVC or layered architecture?

It separates concerns:

- Routes/controllers handle HTTP
- Services contain application logic
- Repositories/data access handle persistence
- Models represent data

### 51. What is DRY?

DRY means “Don't Repeat Yourself.” Share repeated logic without forcing unrelated code to be coupled.

### 52. What is idempotency?

An operation is idempotent when repeated executions have the same intended result. `DELETE /users/1` may be considered idempotent; create requests can produce duplicates unless an idempotency key or uniqueness constraint is used.

## Practical scenarios

### 53. How would you debug a `500` response?

1. Reproduce the request.
2. Inspect server logs and the traceback.
3. Check request payload and route.
4. Check database availability and credentials.
5. Reproduce the failing database operation.
6. Add targeted logging or tests.
7. Fix the root cause and verify.

### 54. How would you improve an API's performance?

- Profile first
- Use indexes for common queries
- Avoid N+1 queries
- Use pagination
- Cache appropriate data
- Use connection pooling
- Compress responses when useful
- Avoid blocking I/O in async routes

### 55. How would you add pagination?

Add `limit` and `offset` query parameters and apply them in SQL:

```python
@app.get("/api/users")
async def get_users(limit: int = 20, offset: int = 0):
    cursor.execute(
        "SELECT id, firstName, lastName, emailId "
        "FROM users ORDER BY id DESC LIMIT %s OFFSET %s",
        (limit, offset),
    )
```

### 56. How would you add authentication?

Typical steps:

1. Store a secure password hash.
2. Create a login endpoint.
3. Verify credentials.
4. Issue an authenticated session or JWT.
5. Require authentication in protected dependencies.
6. Add authorization checks.
7. Use HTTPS and secure cookies/tokens.

### 57. How would you safely update database schema?

Use migration tooling and versioned migrations rather than manually applying ad hoc SQL in every environment.

### 58. How would you deploy a FastAPI application?

Common steps include building a virtual environment or container, setting environment variables/secrets, running database migrations, starting Uvicorn with a production process model, placing it behind a reverse proxy/load balancer, enabling HTTPS, and configuring health checks and monitoring.
