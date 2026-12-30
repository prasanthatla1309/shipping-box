from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.models import Package
from app.packing import UnpackablePackageError, count_boxes

app = FastAPI(title="Shipping Box Calculator", version="1.0.0")


@app.exception_handler(UnpackablePackageError)
async def unpackable_package_handler(
    request: Request, exc: UnpackablePackageError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={
            "detail": {
                "code": "unpackable_package",
                "message": str(exc),
                "package_id": exc.package_id,
            }
        },
    )


@app.post("/packages")
def calculate_boxes(packages: list[Package]) -> dict[str, int]:
    return {"boxes_required": count_boxes(packages)}
