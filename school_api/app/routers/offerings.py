from fastapi import APIRouter, Response, status

from app.schemas.offerings import OfferingInput, OfferingResponse
from app.services.offerings import list_offerings as list_offerings_service
from app.services.offerings import find_offering
from app.services.offerings import create_offering as create_offering_service
from app.services.offerings import replace_offering as replace_offering_service
from app.services.offerings import delete_offering as delete_offering_service

router = APIRouter(prefix="/offerings", tags=["offerings"])


@router.get(
    "", 
    summary="List all offerings",
    response_model=list[OfferingResponse]
)
def list_offerings() -> list[OfferingResponse]:
    """Return every offering currently stored in memory."""
    return list_offerings_service()


@router.get(
    "/{offering_id}", 
    summary="Get one offering",
    response_model=OfferingResponse, 
    responses={404: {"description": "Offering not found"}}
)
def get_offering(offering_id: int) -> OfferingResponse:
    """Return the offering with the requested ID."""
    return find_offering(offering_id)


@router.post(
    "",
    response_model=OfferingResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create an offering",
)
def create_offering(data: OfferingInput) -> OfferingResponse:
    """Create a offering from a validated JSON request body."""
    return create_offering_service(data)


@router.put(
    "/{offering_id}",
    response_model=OfferingResponse,
    summary="Replace a offering",
    description="Replace all editable fields and verify the related course.",
    responses={
        404: {"description": "Offering or related course not found"},
    },
)
def replace_offering(
    offering_id: int,
    data: OfferingInput,
) -> OfferingResponse:
    """Replace an existing offering after checking its related course."""
    return replace_offering_service(offering_id, data)


@router.delete(
    "/{offering_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
    summary="Delete a offering",
    responses={404: {"description": "Offering not found"}},
)
def delete_offering(offering_id: int) -> Response:
    """Remove a offering from the in-memory collection."""
    delete_offering_service(offering_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)