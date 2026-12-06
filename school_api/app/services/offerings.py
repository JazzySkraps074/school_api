from fastapi import HTTPException, status

from app.schemas.offerings import OfferingInput, OfferingResponse
from app.services.courses import find_course
from app.storage import offerings

def list_offerings() -> list[OfferingResponse]:
    """Return every offering currently stored in memory."""
    return offerings


def find_offering(offering_id: int) -> OfferingResponse:
    """Find one offering or return an HTTP 404 error to the client."""
    for offering in offerings:
        if offering.id == offering_id:
            return offering

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Offering not found",
    )


def create_offering(data: OfferingInput) -> OfferingResponse:
    """Create a offering from a validated JSON request body."""
    find_course(data.course_id)
    next_offering_id = max((offering.id for offering in offerings), default=0) + 1

    offering = OfferingResponse(
        id=next_offering_id,
        **data.model_dump(),
    )
    offerings.append(offering)
    return offering


def replace_offering(
    offering_id: int,
    data: OfferingInput,
) -> OfferingResponse:
    """Replace an existing offering after checking its related course."""
    offering = find_offering(offering_id)
    find_course(data.course_id)
    updated_offering = OfferingResponse(
        id=offering_id,
        **data.model_dump(),
    )
    offerings[offerings.index(offering)] = updated_offering
    return updated_offering


def delete_offering(offering_id: int) -> None:
    """Remove a offering from the in-memory collection."""
    offering = find_offering(offering_id)
    offerings.remove(offering)
    return None


def find_course_offerings(course_id: int) -> list[OfferingResponse]:
    """Return the offerings with the requested course ID."""
    find_course(course_id)
    return [
        offering
        for offering in offerings
        if offering.course_id == course_id
    ]