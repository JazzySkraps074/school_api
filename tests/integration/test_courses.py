def test_list_courses_returns_courses(client):
    response = client.get("/courses")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["code"] == "BIO101"
    assert data[1]["code"] == "MATH101"


def test_get_course_returns_matching_course(client):
    course_id = 1
    response = client.get(f"/courses/{course_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == course_id


def test_get_unknown_course_returns_404(client):
    course_id = 999
    response = client.get(f"/courses/{course_id}")
        
    assert response.status_code == 404
    data = response.json()


def test_create_course_returns_created_course(client):
    response = client.post(
        "/courses",
        json={
            "code": "ENG101",
            "title": "English",
            "description": "Introduction to English",
        },
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == "ENG101"
    assert data["id"] > 0


def test_create_course_rejects_invalid_data(client):
    response = client.post(
        "/courses",
        json={
            "code": "A" * 21,
            "title": "English",
            "description": "Introduction to English",
        },
    )
        
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_replace_course_updates_existing_course(client):
    response = client.put(
        "/courses/2",
        json={
            "code": "MATH102",
            "title": "Algebra II",
            "description": "A more advanced algebra course",
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["code"] == "MATH102"
    assert data["id"] == 2


def test_replace_unknown_course_returns_404(client):
    response = client.put(
        "/courses/999",
        json={
            "code": "COSC101",
            "title": "Programming Fundamentals",
            "description": "An introduction to computer programming",
        }
    )
    
    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Course not found"


def test_delete_course_returns_no_content(client):
    create_response = client.post(
            "/courses",
            json={
                "code": "PHYS201",
                "title": "Physics",
                "description": "Introduction to Physics",
            },
        )

    course_id = create_response.json()["id"]
    response = client.delete(f"/courses/{course_id}")

    assert response.status_code == 204
    assert response.content == b""


def test_delete_unknown_course_returns_404(client):
    course_id = 999
    response = client.delete(f"/courses/{course_id}")

    assert response.status_code == 404
    data = response.json()
    assert data["detail"] == "Course not found"
    

def test_delete_course_with_offerings_returns_conflict(client):
    course_id = 1
    response = client.delete(f"/courses/{course_id}")

    assert response.status_code == 409
    data = response.json()
    assert data["detail"] == "Delete the course's offerings before deleting the course"