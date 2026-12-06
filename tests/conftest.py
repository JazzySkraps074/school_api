import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.storage import courses, offerings

@pytest.fixture
def client():
    original_courses = courses.copy()
    original_offerings = offerings.copy()

    try:
        with TestClient(app) as test_client:
            yield test_client
    finally:
        courses[:] = original_courses
        offerings[:] = original_offerings