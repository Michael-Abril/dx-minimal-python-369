from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def root():
    return {"status": "ok", "service": "dx-minimal-python", "python": "3.11"}

@app.get("/health")
def health():
    return {"healthy": True}
