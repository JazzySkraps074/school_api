import pytest
from fastapi import HTTPException

from app.schemas.courses import CourseResponse
from app.schemas.offerings import OfferingResponse
from app.services import courses as course_service
from app.services.courses import find_course

def test_find_course_returns_matching_course():
    course = find_course(1)

    assert course.id == 1
    assert course.code == "BIO101"


def test_find_unknown_course_returns_error():
    with pytest.raises(HTTPException) as error:
        find_course(999)

    assert error.value.status_code == 404
    assert error.value.detail == "Course not found"


def test_delete_course_with_offerings_raises_conflict(monkeypatch):
    course = CourseResponse(
        id=1,
        code="BIO101",
        title="Biology",
        description="Introduction to Biology",
    )
    offering = OfferingResponse(
        id=1,
        course_id=1,
        term="Fall",
        year=2026,
        instructor="Dr. Smith",
    )

    monkeypatch.setattr(course_service, "courses", [course])
    monkeypatch.setattr(course_service, "offerings", [offering])

    with pytest.raises(HTTPException) as error:
        course_service.delete_course(1)

    assert error.value.status_code == 409