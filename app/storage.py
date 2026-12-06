from app.schemas.courses import CourseResponse
from app.schemas.offerings import OfferingResponse

courses: list[CourseResponse] = [
    CourseResponse(
            id=1, 
            code="BIO101",
            title="Biology",
            description="Introduction to Biology"
    ),

    CourseResponse(
            id=2, 
            code="MATH101",
            title="Algebra",
            description="Introduction to Algebra"
    ),
]

offerings: list[OfferingResponse] = [
    OfferingResponse(
            id=1, 
            course_id=1,
            term="Fall",
            year=2026,
            instructor="Dr. Smith"
    ),
    OfferingResponse(
            id=2, 
            course_id=1,
            term="Spring",
            year=2027,
            instructor="Prof. Rivera"
    ),
    OfferingResponse(
            id=3, 
            course_id=2,
            term="Fall",
            year=2026,
            instructor="Dr. James"
    )
]
