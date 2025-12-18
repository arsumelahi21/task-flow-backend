from fastapi import FastAPI, Depends
from app.routes.auth import router as auth_router
from app.routes.projects import router as projects_router
from app.dependencies import get_current_user
from app.routes.tasks import router as tasks_router
from fastapi.middleware.cors import CORSMiddleware
from app.routes.users import router as users_router

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(projects_router)
app.include_router(tasks_router)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "Task Flow Backend running"}

@app.get("/protected")
def protected(user_id: int = Depends(get_current_user)):
    return {"message": "You are authenticated", "user_id": user_id}
