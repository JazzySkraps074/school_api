from fastapi import FastAPI
from app.routers.courses import router as courses_router
from app.routers.offerings import router as offerings_router

app = FastAPI(
    title="School API",
    description="An API of a school system for managing courses and " \
    "course offerings",
)

@app.get("/", tags=["General"], summary="Introduce the API")
def read_root() -> dict[str, str]:
    return {"message": "School API is running"}


@app.get("/health", tags=["General"], summary="Check API health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}

app.include_router(courses_router)
app.include_router(offerings_router)