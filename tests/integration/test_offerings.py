def test_list_offerings_returns_offerings(client):
    response = client.get("/offerings")

    assert response.status_code == 200
    data = response.json()
    assert len(data) == 3
    assert data[0]["course_id"] == data[1]["course_id"]


def test_get_offering_returns_matching_offering(client):
    offering_id = 1
    response = client.get(f"/offerings/{offering_id}")
    
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == offering_id


def test_create_offering_returns_created_offering(client):
    response = client.post(
        "/offerings",
        json={
            "course_id": 2,
            "term": "Spring",
            "year": 2027,
            "instructor": "Prof. Johnson"
        },
    )
    
    assert response.status_code == 201
    data = response.json()
    assert data["term"] == "Spring"
    assert data["year"] >= 2026


def test_create_offering_rejects_invalid_data(client):
    response = client.post(
        "/offerings",
        json={
            "course_id": 2,
            "term": "Test term that is over 20 characters",
            "year": 2026,
            "instructor": "Dr. Young"
        },
    )
        
    assert response.status_code == 422
    data = response.json()
    assert "detail" in data


def test_replace_offering_updates_existing_offering(client):
    response = client.put(
        "/offerings/2",
        json={
            "course_id": 1,
            "term": "Fall",
            "year": 2026,
            "instructor": "Prof. Lopez"
        }
    )

    assert response.status_code == 200
    data = response.json()
    assert data["instructor"] == "Prof. Lopez"
    assert data["course_id"] == 1


def test_delete_offering_returns_no_content(client):
    offering_id = 2
    response = client.delete(f"/offerings/{offering_id}")

    assert response.status_code == 204
    assert response.content == b""