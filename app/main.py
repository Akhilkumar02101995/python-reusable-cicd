import os
from fastapi import FastAPI

APP_ENV = os.getenv("APP_ENV", "development")

app = FastAPI(title="Python DevOps Application")


@app.get("/")
def home():
    return {
        "message": "Python application deployed using GitHub Actions",
        "environment": APP_ENV
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/version")
def version():
    return {"version": "1.0.0"}