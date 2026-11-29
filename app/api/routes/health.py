from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health():
    return {"message": "buddy is up, ready to roll"}
