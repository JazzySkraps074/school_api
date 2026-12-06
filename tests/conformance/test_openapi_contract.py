def test_openapi_documents_core_routes(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200

    paths = response.json()["paths"]

    assert "get" in paths["/courses"]
    assert "post" in paths["/courses"]
    assert "get" in paths["/courses/{course_id}"]
    assert "put" in paths["/courses/{course_id}"]
    assert "delete" in paths["/courses/{course_id}"]

    assert "get" in paths["/offerings"]
    assert "post" in paths["/offerings"]
    assert "get" in paths["/offerings/{offering_id}"]
    assert "put" in paths["/offerings/{offering_id}"]
    assert "delete" in paths["/offerings/{offering_id}"]