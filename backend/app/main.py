from fastapi import FastAPI, Depends
from app.core.config import settings


from datetime import datetime
from typing import Annotated

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import text
from app.db.session import get_db

app = FastAPI(title=settings.app_name)

@app.get("/")
async def home():
    return {"message": "Hello, welcome to the Job Tracker API!"}


@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    # Perform a simple database query to check health
    await db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}

@app.get("/about")
async def about():
    return {"app": "Job Tracker", "version": "1.0.0"}


async def get_time():
    return datetime.now().strftime("%H:%M:%S")

#Demo routes, only for testing for learning Depends
@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    now = datetime.now().strftime("%H:%M:%S")
    return {"Current Time is": now}

@app.get("/greet")
async def greeting(now: Annotated[str, Depends(get_time)]):
    now = datetime.now().strftime("%H:%M:%S")
    return{"message": f"Hello! It's {now}"}

"""
Dependency: Time is dependency
Injection: FastAPI is providing dependency to the function
"""