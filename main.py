from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.middleware.auth_middleware import AuthMiddleware
from app.modules.user.routes import router as user_router
from app.modules.cv.routes import router as cv_router

app = FastAPI(
    title="ATS API",
    description="ATS API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(AuthMiddleware)
app.include_router(user_router)
app.include_router(cv_router)

@app.get("/")
async def root():
    return {"message": "Hello from ATS project"}
