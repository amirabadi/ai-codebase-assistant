from fastapi import APIRouter

from src.application.services.dataset_service import DatasetService

router = APIRouter()

dataset_service = DatasetService()
@router.post("/build")
async def create_dataset():

    dataset_service.build_dataset()