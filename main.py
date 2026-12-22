from fastapi import FastAPI

app = FastAPI(
    title="HMD API",
    description="Open-source AI platform for chat, images and videos",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "project": "HMD API",
        "status": "online",
        "message": "Welcome to HMD AI"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "api": "HMD API"
    }
