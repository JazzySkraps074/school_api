from pydantic import BaseModel, ConfigDict, Field

class OfferingBase(BaseModel):
    """Define fields shared by every Offering schema."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        frozen=True,
    )

    course_id: int = Field(gt=0)
    term: str = Field(min_length=1, max_length=20)
    year: int = Field(ge=2026)
    instructor: str = Field(min_length=1, max_length=100)
    

class OfferingInput(OfferingBase):
    """Validate client-controlled fields for a Offering create or replacement."""


class OfferingResponse(OfferingBase):
    id: int = Field(gt=0)
