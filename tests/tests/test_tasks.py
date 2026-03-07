import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_add_task(client, sample_project, sample_task):
    create_project_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_project_response.json()["data"]["project_id"]
    response = await client.post(f"/api/v1/projects/{project_id}/tasks", json=sample_task)
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert "task_id" in response.json()["data"]

@pytest.mark.asyncio
async def test_list_tasks(client, sample_project):
    create_project_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_project_response.json()["data"]["project_id"]
    response = await client.get(f"/api/v1/projects/{project_id}/tasks")
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert "tasks" in response.json()["data"]

@pytest.mark.asyncio
async def test_update_task_status(client, sample_project, sample_task):
    create_project_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_project_response.json()["data"]["project_id"]
    add_task_response = await client.post(f"/api/v1/projects/{project_id}/tasks", json=sample_task)
    task_id = add_task_response.json()["data"]["task_id"]
    response = await client.patch(f"/api/v1/projects/{project_id}/tasks/{task_id}", json={"status": "in_progress"})
    assert response.status_code == 200
    assert response.json()["success"] is True

@pytest.mark.asyncio
async def test_add_task_validation_error(client, sample_project):
    create_project_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_project_response.json()["data"]["project_id"]
    response = await client.post(f"/api/v1/projects/{project_id}/tasks", json={"title": "", "description": "", "due_date": ""})
    assert response.status_code == 400
    assert response.json()["success"] is False

@pytest.mark.asyncio
async def test_update_task_status_not_found(client, sample_project):
    create_project_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_project_response.json()["data"]["project_id"]
    response = await client.patch(f"/api/v1/projects/{project_id}/tasks/nonexistent-task-id", json={"status": "in_progress"})
    assert response.status_code == 404
    assert response.json()["success"] is False