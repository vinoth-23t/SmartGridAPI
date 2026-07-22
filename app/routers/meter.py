from fastapi import APIRouter

router = APIRouter(
    prefix="/meters",
    tags=["Smart Meters"]
)

@router.get("/")
def get_all_meters():
    return {
        "message": "Meter API is working."
    }