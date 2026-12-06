from pydantic import BaseModel, ConfigDict, Field

class CourseBase(BaseModel):
    """Define fields shared by every Course schema."""

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
        frozen=True,
    )

    code: str = Field(min_length=1, max_length=20)
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(max_length=500)
    

class CourseInput(CourseBase):
    """Validate client-controlled fields for a Course create or replacement."""


class CourseResponse(CourseBase):
    id: int = Field(gt=0)