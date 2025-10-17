"""Pydantic schemas for validating API payloads."""
from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field

from .models import RequestStatus


class CreateRequest(BaseModel):
    employee_name: str = Field(..., min_length=1, max_length=100)
    item_name: str = Field(..., min_length=1, max_length=100)
    quantity: int = Field(..., ge=1)
    justification: str = Field(..., min_length=1, max_length=500)


class DecisionPayload(BaseModel):
    approver: str = Field(..., min_length=1, max_length=100)
    reason: Optional[str] = Field(None, max_length=500)


class RequestResponse(BaseModel):
    id: int
    employee_name: str
    item_name: str
    quantity: int
    justification: str
    status: RequestStatus
    created_at: datetime
    updated_at: datetime
    approver: Optional[str]
    decision_reason: Optional[str]

    class Config:
        orm_mode = True


class UpdateStatusResponse(BaseModel):
    request: RequestResponse


class RequestListResponse(BaseModel):
    requests: list[RequestResponse]
