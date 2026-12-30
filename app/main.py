from fastapi import FastAPI

from app.api.routes import router
from app.exceptions.handlers import (
    UnpackablePackageError,
    handle_unpackable_package,
)

app = FastAPI(title="Shipping Box Calculator")
app.include_router(router)


app.add_exception_handler(UnpackablePackageError, handle_unpackable_package)

# if __name__ == "__main__":
#     import uvicorn

#     uvicorn.run(app, port=8000)

