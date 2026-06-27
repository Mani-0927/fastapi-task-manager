def test_create_task(client):
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Test Task", "description": "This is a test task description"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "This is a test task description"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data
    assert "updated_at" in data

def test_create_task_validation(client):
    # Empty title should fail validation
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "", "description": "No title"}
    )
    assert response.status_code == 422

def test_read_task_by_id(client):
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Specific Task", "description": "Find me"}
    )
    task_id = response.json()["id"]

    response_get = client.get(f"/api/v1/tasks/{task_id}")
    assert response_get.status_code == 200
    assert response_get.json()["title"] == "Specific Task"

def test_read_task_not_found(client):
    response = client.get("/api/v1/tasks/99999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task with ID 99999 not found"

def test_update_task(client):
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Task to Update"}
    )
    task_id = response.json()["id"]

    response_update = client.put(
        f"/api/v1/tasks/{task_id}",
        json={"title": "Updated Task Name", "completed": True}
    )
    assert response_update.status_code == 200
    data = response_update.json()
    assert data["title"] == "Updated Task Name"
    assert data["completed"] is True

def test_delete_task(client):
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Task to Delete"}
    )
    task_id = response.json()["id"]

    response_delete = client.delete(f"/api/v1/tasks/{task_id}")
    assert response_delete.status_code == 200
    
    # Confirm deletion
    response_get = client.get(f"/api/v1/tasks/{task_id}")
    assert response_get.status_code == 404

def test_filter_and_search_tasks(client):
    client.post("/api/v1/tasks/", json={"title": "Buy groceries", "completed": False})
    client.post("/api/v1/tasks/", json={"title": "Clean room", "completed": True})
    client.post("/api/v1/tasks/", json={"title": "Do laundry", "completed": False})

    # Search for "Buy"
    response_search = client.get("/api/v1/tasks/?search=Buy")
    assert response_search.status_code == 200
    data_search = response_search.json()
    assert len(data_search["items"]) >= 1
    assert data_search["items"][0]["title"] == "Buy groceries"

    # Filter completed
    response_completed = client.get("/api/v1/tasks/?completed=true")
    assert response_completed.status_code == 200
    for item in response_completed.json()["items"]:
        assert item["completed"] is True
