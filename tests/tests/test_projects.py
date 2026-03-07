import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_create_project(client, sample_project):
    response = await client.post("/api/v1/projects", json=sample_project)
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert "project_id" in response.json()["data"]

@pytest.mark.asyncio
async def test_list_projects(client):
    response = await client.get("/api/v1/projects")
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert "projects" in response.json()["data"]

@pytest.mark.asyncio
async def test_get_project(client, sample_project):
    create_response = await client.post("/api/v1/projects", json=sample_project)
    project_id = create_response.json()["data"]["project_id"]
    response = await client.get(f"/api/v1/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["data"]["project_id"] == project_id

@pytest.mark.asyncio
async def test_create_project_validation_error(client):
    response = await client.post("/api/v1/projects", json={"name": "", "description": ""})
    assert response.status_code == 400
    assert response.json()["success"] is False

@pytest.mark.asyncio
async def test_get_project_not_found(client):
    response = await client.get("/api/v1/projects/nonexistent-id")
    assert response.status_code == 404
    assert response.json()["success"] is False