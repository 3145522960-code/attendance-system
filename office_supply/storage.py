"""Simple file-based persistence for office supply requests."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, List, Sequence

from .models import OfficeSupplyRequest


class RequestRepository:
    """Persist requests to a JSON file."""

    def __init__(self, storage_path: Path) -> None:
        self._storage_path = storage_path
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)
        if not self._storage_path.exists():
            self._storage_path.write_text("[]", encoding="utf-8")

    def list(self) -> List[OfficeSupplyRequest]:
        raw = json.loads(self._storage_path.read_text(encoding="utf-8"))
        return [OfficeSupplyRequest.from_dict(item) for item in raw]

    def save_all(self, requests: Iterable[OfficeSupplyRequest]) -> None:
        raw = [request.to_dict() for request in requests]
        self._storage_path.write_text(json.dumps(raw, indent=2), encoding="utf-8")

    @staticmethod
    def _next_id_from(requests: Sequence[OfficeSupplyRequest]) -> int:
        return max((request.id for request in requests), default=0) + 1

    def add(self, request: OfficeSupplyRequest) -> OfficeSupplyRequest:
        requests = self.list()
        request.id = self._next_id_from(requests)
        requests.append(request)
        self.save_all(requests)
        return request

    def update(self, request: OfficeSupplyRequest) -> None:
        requests = self.list()
        for index, existing in enumerate(requests):
            if existing.id == request.id:
                requests[index] = request
                break
        else:
            raise ValueError(f"Request with id={request.id} not found")
        self.save_all(requests)

    def get(self, request_id: int) -> OfficeSupplyRequest:
        for request in self.list():
            if request.id == request_id:
                return request
        raise ValueError(f"Request with id={request_id} not found")
