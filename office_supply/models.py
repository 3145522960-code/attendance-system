"""Domain models for office supply requests."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class RequestStatus(str, Enum):
    """Enumeration of supported request states."""

    PENDING = "pending"
    APPROVED = "approved"
    DENIED = "denied"


@dataclass
class OfficeSupplyRequest:
    """Represents a single office supply request from an employee."""

    employee_name: str
    item_name: str
    quantity: int
    justification: str
    id: int = field(default_factory=int)
    status: RequestStatus = field(default=RequestStatus.PENDING)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)
    approver: Optional[str] = None
    decision_reason: Optional[str] = None

    def approve(self, approver: str, reason: Optional[str] = None) -> None:
        self.status = RequestStatus.APPROVED
        self.approver = approver
        self.decision_reason = reason
        self.updated_at = datetime.utcnow()

    def deny(self, approver: str, reason: Optional[str] = None) -> None:
        self.status = RequestStatus.DENIED
        self.approver = approver
        self.decision_reason = reason
        self.updated_at = datetime.utcnow()

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "employee_name": self.employee_name,
            "item_name": self.item_name,
            "quantity": self.quantity,
            "justification": self.justification,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
            "approver": self.approver,
            "decision_reason": self.decision_reason,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "OfficeSupplyRequest":
        return cls(
            id=data["id"],
            employee_name=data["employee_name"],
            item_name=data["item_name"],
            quantity=data["quantity"],
            justification=data["justification"],
            status=RequestStatus(data.get("status", RequestStatus.PENDING.value)),
            created_at=datetime.fromisoformat(data["created_at"]),
            updated_at=datetime.fromisoformat(data["updated_at"]),
            approver=data.get("approver"),
            decision_reason=data.get("decision_reason"),
        )
