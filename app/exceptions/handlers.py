from fastapi import Request
from fastapi.responses import JSONResponse


class UnpackablePackageError(ValueError):
    def __init__(self, package_id: int) -> None:
        self.package_id = package_id
        super().__init__(f"Package {package_id} does not fit in any available box.")


async def handle_unpackable_package(
    _request: Request, exc: UnpackablePackageError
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
