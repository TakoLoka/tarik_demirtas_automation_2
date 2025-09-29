import json
import os
import pytest

# Parameterize per extra status
@pytest.mark.parametrize("statuses,expected_code", [(["available"], 200), (["available", "pending"], 200), (["available", "pending", "sold"], 200)])
def test_get_pet_by_status(api, statuses, expected_code):
    resp = api.get("pet/findByStatus", params={"status": statuses})
    assert resp.status_code == expected_code
    data = resp.json()
    assert len(data) > 0

# Try empty status request
def test_get_pet_by_status_empty(api):
    resp = api.get("pet/findByStatus", params={"status": []})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) == 0
    
# Try invalid status request. I was expecting 400 here as shown in swagger...
def test_get_pet_by_status_wrong(api):
    resp = api.get("pet/findByStatus", params={"status": "i_like_cats_more"})
    assert resp.status_code == 400

# This function is getting 404 for available pets as in below. Verified inside findByStatus request...
def test_get_single_pet(api):
    get_pet = 10000
    resp = api.get(f"/pet/{get_pet}")
    
    assert resp.status_code == 200
    data = resp.json()
    assert len(data) > 0
    assert len(data["name"]) > 0

# Try a right pet POST request
def test_post_pet_right(api):
    new_pet = {
        "name": "doggey",
        "status": "available",
    }
    
    resp = api.post("/pet", json=new_pet)
    assert resp.status_code == 200
    
    body = resp.json()
    assert body["name"] == new_pet["name"]
    assert body["status"] == new_pet["status"]
    
# Try an empty pet POST request for image
def test_post_pet_image_empty(api):
    pet_id = 739415
    resp = api.upload_empty_multipart(f"/pet/{pet_id}/uploadImage")
    # Petstore may respond 200 with a message, or 415 if it rejects empty bodies.
    assert resp.status_code == 415
    # Print/inspect server response for visibility in logs
    try:
        print("Response JSON:", json.dumps(resp.json(), indent=2))
    except Exception:
        print("Response Text:", resp.text)

# Try a right pet POST request for image
def test_post_pet_image(api):
    pet_id = 739415
    # Get the file
    project_root = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(project_root, ".."))
    file_path = os.path.join(root_dir, "dog.png")
    assert os.path.exists(file_path)
    
    resp = api.upload_file(f"/pet/{pet_id}/uploadImage", file_path)
    assert resp.status_code == 200
    
# Try an empty pet POST request
def test_post_pet_empty(api):
    resp = api.post("/pet")
    assert resp.status_code == 405
    
# Try an empty pet POST request to modify
def test_post_pet_empty(api):
    pet_data = {
        "id": 739415,
        "name": "doggey",
        "status": "available",
    }
    resp = api.post(f"/pet/{pet_data['id']}", json=pet_data)
    assert resp.status_code == 200
    
# Try a right pet PUT request with an existing pet
def test_put_pet_change(api):
    change_pet = {
        "id": 739415,
        "name": "doggo",
        "status": "available",
    }
    resp = api.put("/pet", json=change_pet)
    assert resp.status_code == 200
    
# Try a right pet PUT request with a non existing pet.
def test_put_pet_change(api):
    change_pet = {
        "id": 1234567876543,
        "name": "doggo",
        "status": "available",
    }
    resp = api.put("/pet", json=change_pet)
    assert resp.status_code == 405

# Try a right pet DELETE request with an existing pet
def test_delete_pet(api):
    delete_pet = 739415
    resp = api.put(f"/pet/{delete_pet}")
    assert resp.status_code == 200
    
# Try a right pet DELETE request with a non existing pet (invalid petId).
def test_delete_pet_wrong_id(api):
    delete_pet = 123456787654
    resp = api.put(f"/pet/{delete_pet}")
    assert resp.status_code == 405