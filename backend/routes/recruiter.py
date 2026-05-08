#  recruiters
from fastapi import APIRouter

router = APIRouter()

@router.get("/dashboard")
def recruiter_dashboard():
    return {
        "message" : "Recruiter dashboard working"
    }