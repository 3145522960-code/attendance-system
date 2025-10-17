"""FastAPI application for managing office supply requests."""
from __future__ import annotations

from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, status

from .models import OfficeSupplyRequest
from .schemas import (
    CreateRequest,
    DecisionPayload,
    RequestListResponse,
    RequestResponse,
    UpdateStatusResponse,
)
from .storage import RequestRepository

app = FastAPI(title="Office Supply Request Service")


def get_repository() -> RequestRepository:
    storage_path = Path(__file__).resolve().parent / "data" / "requests.json"
    return RequestRepository(storage_path)


@app.post("/requests", response_model=RequestResponse, status_code=status.HTTP_201_CREATED)
def create_request(payload: CreateRequest, repo: RequestRepository = Depends(get_repository)):
    request = OfficeSupplyRequest(
        employee_name=payload.employee_name,
        item_name=payload.item_name,
        quantity=payload.quantity,
        justification=payload.justification,
    )
    created = repo.add(request)
    return RequestResponse(**created.to_dict())


@app.get("/requests", response_model=RequestListResponse)
def list_requests(repo: RequestRepository = Depends(get_repository)):
    requests = [RequestResponse(**request.to_dict()) for request in repo.list()]
    return RequestListResponse(requests=requests)


@app.patch("/requests/{request_id}/approve", response_model=UpdateStatusResponse)
def approve_request(
    request_id: int,
    payload: DecisionPayload,
    repo: RequestRepository = Depends(get_repository),
):
    try:
        request = repo.get(request_id)
    except ValueError as exc:  # pragma: no cover - defensive branch
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    request.approve(payload.approver, payload.reason)
    repo.update(request)
    return UpdateStatusResponse(request=RequestResponse(**request.to_dict()))


@app.patch("/requests/{request_id}/deny", response_model=UpdateStatusResponse)
def deny_request(
    request_id: int,
    payload: DecisionPayload,
    repo: RequestRepository = Depends(get_repository),
):
    try:
        request = repo.get(request_id)
    except ValueError as exc:  # pragma: no cover - defensive branch
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc

    request.deny(payload.approver, payload.reason)
    repo.update(request)
    return UpdateStatusResponse(request=RequestResponse(**request.to_dict()))
