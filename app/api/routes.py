from fastapi import APIRouter

from app.models.schemas import Package
from app.services.packing_service import count_boxes

router = APIRouter()


@router.post("/packages")
def calculate_boxes(packages: list[Package]) -> dict[str, int]:
    return {"boxes_required": count_boxes(packages)}
