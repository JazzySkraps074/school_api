from fastapi import HTTPException, status

from app.schemas.courses import CourseInput, CourseResponse
from app.storage import courses, offerings

def list_courses() -> list[CourseResponse]:
    """Return every course currently stored in memory."""
    return courses


def find_course(course_id: int) -> CourseResponse:
    """Find one course or return an HTTP 404 error to the client."""
    for course in courses:
        if course.id == course_id:
            return course

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Course not found",
    )


def create_course(data: CourseInput) -> CourseResponse:
    """Create a course from a validated JSON request body."""
    next_course_id = max((course.id for course in courses), default=0) + 1
    course = CourseResponse(
        id=next_course_id,
        **data.model_dump(),
    )
    courses.append(course)
    return course


def replace_course(
    course_id: int, data: CourseInput) -> CourseResponse:
    """Replace the info of an existing course."""
    course = find_course(course_id)
    updated_course = CourseResponse(
        id=course_id,
        **data.model_dump(),
    )
    courses[courses.index(course)] = updated_course
    return updated_course


def delete_course(course_id: int) -> None:
    """Remove a course from the in-memory collection."""
    course = find_course(course_id)

    if any(offering.course_id == course_id for offering in offerings):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Delete the course's offerings before deleting the course",
        )

    courses.remove(course)
    return None