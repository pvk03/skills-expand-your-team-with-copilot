"""Saree shop FastAPI application."""

import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from .backend import database, routers

app = FastAPI(
    title="Indian Saree Shop API",
    description="Browse saree varieties and place saree orders.",
)

database.init_database()

current_dir = Path(__file__).parent
app.mount(
    "/static",
    StaticFiles(directory=os.path.join(current_dir, "static")),
    name="static",
)


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


app.include_router(routers.activities.router)
