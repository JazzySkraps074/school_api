import pytest
from fastapi import HTTPException

from app.services.offerings import find_offering

def test_find_offering_returns_matching_offering():
    offering = find_offering(1)

    assert offering.id == 1
    assert offering.instructor == "Dr. Smith"


def test_find_unknown_offering_returns_error():
    with pytest.raises(HTTPException) as error:
        find_offering(999)

    assert error.value.status_code == 404
    assert error.value.detail == "Offering not found"