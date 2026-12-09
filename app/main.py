
from fastapi import FastAPI

app = FastAPI(title="Python DevOps Application")


@app.get("/")
def home():
    return {
        "message": "Python application deployed using GitHub Actions and AWS EKS",
        "environment": "AWS"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/version")
def version():
    return {
        "version": "1.0.0"
    }
