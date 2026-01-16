import requests

BASE_URL = "http://127.0.0.1:8000"

USERNAME = "admin"
PASSWORD = "admin"


# ---------- AUTH HELPERS ----------

def get_token():
    response = requests.post(f"{BASE_URL}/auth/token",json={"username": USERNAME, "password": PASSWORD},)
    assert response.status_code == 200
    return response.json()["access_token"]


def auth_headers():
    token = get_token()
    return {"Authorization": f"Bearer {token}"}


# ---------- AUTH TESTS ----------

def test_get_token_success():
    response = requests.post(
        f"{BASE_URL}/auth/token",
        json={"username": USERNAME, "password": PASSWORD},
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_get_token_invalid():
    response = requests.post(
        f"{BASE_URL}/auth/token",
        json={"username": "wrong", "password": "wrong"},
    )
    assert response.status_code == 401


# ---------- EMPLOYEE TESTS ----------

def test_create_employee():
    response = requests.post(
        f"{BASE_URL}/api/employees/",
        headers=auth_headers(),
        json={
            "name": "John Doe",
            "email": "john.doe@test.com",
            "department": "HR",
            "role": "Manager",
        },
    )
    assert response.status_code == 201


def test_create_duplicate_email():
    response = requests.post(
        f"{BASE_URL}/api/employees/",
        headers=auth_headers(),
        json={
            "name": "Duplicate",
            "email": "john.doe@test.com",
            "department": "HR",
            "role": "Manager",
        },
    )
    assert response.status_code == 400



def test_list_employees_second_page():
    response = requests.get(
        f"{BASE_URL}/api/employees/?page=2",
        headers=auth_headers(),
    )
    assert response.status_code == 404

def test_list_employees_invalid_page():
    response = requests.get(
        f"{BASE_URL}/api/employees/?page=0",
        headers=auth_headers(),
    )
    assert response.status_code in (200, 422)



def test_list_employees():
    response = requests.get(
        f"{BASE_URL}/api/employees/",
        headers=auth_headers(),
    )
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_get_employee_by_id():
    response = requests.get(
        f"{BASE_URL}/api/employees/1/",
        headers=auth_headers(),
    )
    assert response.status_code == 200

    data = response.json()
    assert "id" in data
    assert "name" in data
    assert "email" in data

def test_get_employee_by_id_invalid_id():
    response = requests.get(
        f"{BASE_URL}/api/employees/23124/",
        headers=auth_headers(),
    )
    assert response.status_code == 404

def test_filter_employees_by_department():
    response = requests.get(
        f"{BASE_URL}/api/employees/?department=HR",
        headers=auth_headers(),
    )
    assert response.status_code == 200

    for emp in response.json():
        assert emp["department"] == "HR"

def test_filter_employees_by_role():
    response = requests.get(
        f"{BASE_URL}/api/employees/?role=Manager",
        headers=auth_headers(),
    )
    assert response.status_code == 200

    for emp in response.json():
        assert emp["role"] == "Manager"

def test_filter_employees_no_match():
    response = requests.get(
        f"{BASE_URL}/api/employees/?department=UNKNOWN",
        headers=auth_headers(),
    )
    assert response.status_code == 404





def test_get_employee_not_found():
    response = requests.get(
        f"{BASE_URL}/api/employees/9999/",
        headers=auth_headers(),
    )
    assert response.status_code == 404


def test_update_employee_not_found():
    response = requests.put(
        f"{BASE_URL}/api/employees/9999/",
        headers=auth_headers(),
        json={"name": "Updated Name"},
    )
    assert response.status_code == 404


def test_delete_employee_not_found():
    response = requests.delete(
        f"{BASE_URL}/api/employees/9999/",
        headers=auth_headers(),
    )
    assert response.status_code == 404



def test_delete_employee():
    response = requests.delete(
        f"{BASE_URL}/api/employees/1/",
        headers=auth_headers(),
    )
    assert response.status_code == 204
