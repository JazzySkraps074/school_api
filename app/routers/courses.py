from fastapi import APIRouter, Response, status

from app.schemas.courses import CourseInput, CourseResponse
from app.schemas.offerings import OfferingResponse
from app.services.courses import list_courses as list_courses_service
from app.services.courses import find_course 
from app.services.courses import create_course as create_course_service
from app.services.courses import replace_course as replace_course_service
from app.services.courses import delete_course as delete_course_service
from app.services.offerings import find_course_offerings

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get(
    "", 
    summary="List all courses",
    response_model=list[CourseResponse]
)
def list_courses() -> list[CourseResponse]:
    """Return every course currently stored in memory."""
    return list_courses_service()


@router.get(
    "/{course_id}", 
    summary="Get one course",
    response_model=CourseResponse
)
def get_course(course_id: int) -> CourseResponse:
    """Return the course with the requested ID."""
    return find_course(course_id)


@router.post (
    "",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a course",
)
def create_course(data: CourseInput) -> CourseResponse:
    """Create a course from a validated JSON request body."""
    return create_course_service(data)


@router.put("/{course_id}",
            response_model=CourseResponse, 
            summary="Replace a course")

def replace_course(
    course_id: int,
    data: CourseInput,
) -> CourseResponse:
    """Replace the info of an existing course."""
    return replace_course_service(course_id, data)


@router.delete(
    "/{course_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
    summary="Delete a course",
)

def delete_course(
    course_id: int
    ) -> Response:
    """Remove a course from the in-memory collection."""
    return delete_course_service(course_id)


@router.get("/{course_id}/offerings", 
    summary="List offerings of a course",
    response_model=list[OfferingResponse]
)

def list_course_offerings(course_id: int) -> list[OfferingResponse]:
    """Return the offerings with the requested course ID."""
    delete_course_service(course_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)