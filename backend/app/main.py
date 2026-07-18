from fastapi import FastAPI
from app.routers.auth import router as auth_router
from app.routers.upload import router as upload_router

app = FastAPI(
    title="CyberGuard AI",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(upload_router)

@app.get("/")
def home():
    return {
        "message": "CyberGuard AI Backend Running"
    }