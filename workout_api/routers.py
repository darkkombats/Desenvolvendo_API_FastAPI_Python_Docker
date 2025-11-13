from fastapi import APIRouter

from .atleta.controller import router as atleta_router

router = APIRouter()
router.include_router(atleta_router, prefix="/athletes", tags=["athletes"])
