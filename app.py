import hashlib
import os
import secrets
from contextlib import closing
from pathlib import Path
from typing import Any

import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent


def database_config() -> dict[str, Any]:
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", "3306")),
        "user": os.getenv("DB_USER", "root"),
        "password": os.getenv("DB_PASSWORD", ""),
        "database": os.getenv("DB_NAME", "crudpython"),
    }


def connect_database():
    return mysql.connector.connect(**database_config())


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 120000)
    return f"pbkdf2_sha256:{salt}:{digest.hex()}"


class UserInput(BaseModel):
    firstName: str = Field(min_length=2, max_length=50)
    lastName: str = Field(min_length=2, max_length=50)
    emailId: EmailStr
    password: str = Field(min_length=8, max_length=72)


class UserUpdate(BaseModel):
    firstName: str = Field(min_length=2, max_length=50)
    lastName: str = Field(min_length=2, max_length=50)
    emailId: EmailStr
    password: str | None = Field(default=None, min_length=8, max_length=72)


app = FastAPI(
    title="CRUD Python API",
    docs_url="/docs",
    redoc_url=None,
    redirect_slashes=False,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["Content-Type"],
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.exception_handler(404)
async def not_found(request: Request, exc):
    return JSONResponse(
        status_code=404,
        content={"success": False, "message": f"URL not found: {request.url.path}"},
    )


@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/api/users")
async def get_users():
    try:
        with closing(connect_database()) as database:
            with closing(database.cursor(dictionary=True)) as cursor:
                cursor.execute(
                    "SELECT id, firstName, lastName, emailId FROM users ORDER BY id DESC"
                )
                users = cursor.fetchall()
        return {"success": True, "data": users}
    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=f"Database error: {error}") from error


@app.get("/api/users/{user_id}")
async def get_user(user_id: int):
    try:
        with closing(connect_database()) as database:
            with closing(database.cursor(dictionary=True)) as cursor:
                cursor.execute(
                    "SELECT id, firstName, lastName, emailId FROM users WHERE id = %s",
                    (user_id,),
                )
                user = cursor.fetchone()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return {"success": True, "data": user}
    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=f"Database error: {error}") from error


@app.post("/api/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: UserInput):
    try:
        with closing(connect_database()) as database:
            with closing(database.cursor()) as cursor:
                cursor.execute(
                    """INSERT INTO users (firstName, lastName, emailId, password)
                       VALUES (%s, %s, %s, %s)""",
                    (
                        user.firstName,
                        user.lastName,
                        str(user.emailId).lower(),
                        hash_password(user.password),
                    ),
                )
                user_id = cursor.lastrowid
            database.commit()
        return {
            "success": True,
            "message": "User created successfully",
            "data": {"id": user_id},
        }
    except mysql.connector.IntegrityError as error:
        raise HTTPException(status_code=409, detail="Email already exists") from error
    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=f"Database error: {error}") from error


@app.put("/api/users/{user_id}")
async def update_user(user_id: int, user: UserUpdate):
    try:
        with closing(connect_database()) as database:
            with closing(database.cursor()) as cursor:
                cursor.execute("SELECT id FROM users WHERE id = %s", (user_id,))
                if cursor.fetchone() is None:
                    raise HTTPException(status_code=404, detail="User not found")

                if user.password:
                    cursor.execute(
                        """UPDATE users
                           SET firstName=%s, lastName=%s, emailId=%s, password=%s
                           WHERE id=%s""",
                        (
                            user.firstName,
                            user.lastName,
                            str(user.emailId).lower(),
                            hash_password(user.password),
                            user_id,
                        ),
                    )
                else:
                    cursor.execute(
                        """UPDATE users
                           SET firstName=%s, lastName=%s, emailId=%s
                           WHERE id=%s""",
                        (
                            user.firstName,
                            user.lastName,
                            str(user.emailId).lower(),
                            user_id,
                        ),
                    )
            database.commit()
        return {"success": True, "message": "User updated successfully"}
    except mysql.connector.IntegrityError as error:
        raise HTTPException(status_code=409, detail="Email already exists") from error
    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=f"Database error: {error}") from error


@app.delete("/api/users/{user_id}")
async def delete_user(user_id: int):
    try:
        with closing(connect_database()) as database:
            with closing(database.cursor()) as cursor:
                cursor.execute("DELETE FROM users WHERE id = %s", (user_id,))
                deleted = cursor.rowcount
            database.commit()
        if deleted == 0:
            raise HTTPException(status_code=404, detail="User not found")
        return {"success": True, "message": "User deleted successfully"}
    except mysql.connector.Error as error:
        raise HTTPException(status_code=500, detail=f"Database error: {error}") from error
