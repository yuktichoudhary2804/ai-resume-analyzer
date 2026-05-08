from fastapi import FastAPI
from routes import seeker, recruiter
app = FastAPI(title="AI Resume Intelligence Platform")

@app.get("/")
def home():
    return {"message": "AI Resume Analyzer backend Running"}

app.include_router(
    seeker.router,
    prefix="/seeker",
    tags=["Job Seeker"]
)

app.include_router(
    recruiter.router,
    prefix="/recruiter",
    tags=["Job Recruiter"]
)

@app.get("/")
def home():
    return {
        "message" : "Backend Running"
    }
