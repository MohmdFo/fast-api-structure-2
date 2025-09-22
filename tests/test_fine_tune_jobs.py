import pytest
from fastapi.testclient import TestClient


def test_create_fine_tune_job(client: TestClient, test_user_data, test_fine_tune_job_data):
    """Test creating a fine-tune job."""
    # Register and login user
    client.post("/api/v1/auth/register", json=test_user_data)
    login_response = client.post("/api/v1/auth/login", data={
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    })
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create fine-tune job
    response = client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data, headers=headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == test_fine_tune_job_data["name"]
    assert data["model_name"] == test_fine_tune_job_data["model_name"]
    assert data["status"] == "pending"
    assert "id" in data


def test_get_fine_tune_jobs(client: TestClient, test_user_data, test_fine_tune_job_data):
    """Test getting fine-tune jobs."""
    # Register and login user
    client.post("/api/v1/auth/register", json=test_user_data)
    login_response = client.post("/api/v1/auth/login", data={
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    })
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a fine-tune job
    client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data, headers=headers)
    
    # Get fine-tune jobs
    response = client.get("/api/v1/fine-tune-jobs/", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "items" in data
    assert "total" in data
    assert len(data["items"]) == 1
    assert data["items"][0]["name"] == test_fine_tune_job_data["name"]


def test_get_fine_tune_job_by_id(client: TestClient, test_user_data, test_fine_tune_job_data):
    """Test getting a specific fine-tune job by ID."""
    # Register and login user
    client.post("/api/v1/auth/register", json=test_user_data)
    login_response = client.post("/api/v1/auth/login", data={
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    })
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a fine-tune job
    create_response = client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data, headers=headers)
    job_id = create_response.json()["id"]
    
    # Get the fine-tune job
    response = client.get(f"/api/v1/fine-tune-jobs/{job_id}", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == job_id
    assert data["name"] == test_fine_tune_job_data["name"]


def test_update_fine_tune_job(client: TestClient, test_user_data, test_fine_tune_job_data):
    """Test updating a fine-tune job."""
    # Register and login user
    client.post("/api/v1/auth/register", json=test_user_data)
    login_response = client.post("/api/v1/auth/login", data={
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    })
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a fine-tune job
    create_response = client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data, headers=headers)
    job_id = create_response.json()["id"]
    
    # Update the fine-tune job
    update_data = {
        "name": "Updated Fine-tune Job",
        "description": "Updated description"
    }
    response = client.put(f"/api/v1/fine-tune-jobs/{job_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == update_data["name"]
    assert data["description"] == update_data["description"]


def test_delete_fine_tune_job(client: TestClient, test_user_data, test_fine_tune_job_data):
    """Test deleting a fine-tune job."""
    # Register and login user
    client.post("/api/v1/auth/register", json=test_user_data)
    login_response = client.post("/api/v1/auth/login", data={
        "username": test_user_data["username"],
        "password": test_user_data["password"]
    })
    token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}
    
    # Create a fine-tune job
    create_response = client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data, headers=headers)
    job_id = create_response.json()["id"]
    
    # Delete the fine-tune job
    response = client.delete(f"/api/v1/fine-tune-jobs/{job_id}", headers=headers)
    assert response.status_code == 200
    assert "deleted successfully" in response.json()["message"]
    
    # Try to get the deleted job
    response = client.get(f"/api/v1/fine-tune-jobs/{job_id}", headers=headers)
    assert response.status_code == 404


def test_unauthorized_access(client: TestClient, test_fine_tune_job_data):
    """Test that unauthorized users cannot access fine-tune jobs."""
    response = client.post("/api/v1/fine-tune-jobs/", json=test_fine_tune_job_data)
    assert response.status_code == 401
