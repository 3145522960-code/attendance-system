from fastapi.testclient import TestClient

from office_supply.app import app
from office_supply.storage import RequestRepository


def override_repo(tmp_path):
    storage_path = tmp_path / "requests.json"
    return RequestRepository(storage_path)


def test_create_and_list_requests(tmp_path, monkeypatch):
    repo = override_repo(tmp_path)
    monkeypatch.setattr("office_supply.app.get_repository", lambda: repo)

    client = TestClient(app)

    create_response = client.post(
        "/requests",
        json={
            "employee_name": "Alice",
            "item_name": "Notebooks",
            "quantity": 3,
            "justification": "For meeting notes",
        },
    )

    assert create_response.status_code == 201
    data = create_response.json()
    assert data["employee_name"] == "Alice"
    assert data["status"] == "pending"

    list_response = client.get("/requests")
    assert list_response.status_code == 200
    list_data = list_response.json()
    assert len(list_data["requests"]) == 1


def test_approve_request(tmp_path, monkeypatch):
    repo = override_repo(tmp_path)
    monkeypatch.setattr("office_supply.app.get_repository", lambda: repo)
    client = TestClient(app)

    create_response = client.post(
        "/requests",
        json={
            "employee_name": "Bob",
            "item_name": "Pens",
            "quantity": 5,
            "justification": "Team usage",
        },
    )
    request_id = create_response.json()["id"]

    approve_response = client.patch(
        f"/requests/{request_id}/approve",
        json={"approver": "Manager", "reason": "Reasonable"},
    )
    assert approve_response.status_code == 200
    assert approve_response.json()["request"]["status"] == "approved"


def test_deny_request(tmp_path, monkeypatch):
    repo = override_repo(tmp_path)
    monkeypatch.setattr("office_supply.app.get_repository", lambda: repo)
    client = TestClient(app)

    create_response = client.post(
        "/requests",
        json={
            "employee_name": "Carol",
            "item_name": "Staplers",
            "quantity": 2,
            "justification": "For new hires",
        },
    )
    request_id = create_response.json()["id"]

    deny_response = client.patch(
        f"/requests/{request_id}/deny",
        json={"approver": "Manager", "reason": "Out of budget"},
    )
    assert deny_response.status_code == 200
    assert deny_response.json()["request"]["status"] == "denied"
