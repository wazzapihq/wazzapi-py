from __future__ import annotations

from .. import models
from .base import BaseResource


class DevicesResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        search: str | None = None,
        sort_by: str | None = None,
        sort_order: str | None = None,
    ) -> models.DeviceListResponse:
        return self._client._request(
            "GET",
            "/api/v1/devices",
            params={
                "limit": limit,
                "offset": offset,
                "status": status,
                "search": search,
                "sort_by": sort_by,
                "sort_order": sort_order,
            },
            response_model=models.DeviceListResponse,
        )

    def get(self, device_id: str) -> models.DeviceResponse:
        return self._client._request(
            "GET",
            f"/api/v1/devices/{device_id}",
            response_model=models.DeviceResponse,
        )

    def link(self, payload: dict) -> dict:
        return self._client._request(
            "POST",
            "/api/v1/devices",
            json_body=payload,
            response_model=dict,
        )

    def get_qr(self, device_id: str) -> dict:
        return self._client._request(
            "GET",
            f"/api/v1/devices/{device_id}/qr",
            response_model=dict,
        )

    def pair_phone(self, device_id: str, phone: str) -> dict:
        return self._client._request(
            "POST",
            f"/api/v1/devices/{device_id}/pair-phone",
            json_body={"phone": phone},
            response_model=dict,
        )

    def get_status(self, device_id: str) -> dict:
        return self._client._request(
            "GET",
            f"/api/v1/devices/{device_id}/status",
            response_model=dict,
        )

    def disconnect(self, device_id: str) -> dict:
        return self._client._request(
            "POST",
            f"/api/v1/devices/{device_id}/disconnect",
            response_model=dict,
        )

    def reconnect(self, device_id: str) -> dict:
        return self._client._request(
            "POST",
            f"/api/v1/devices/{device_id}/reconnect",
            response_model=dict,
        )

    def get_proxy(self, device_id: str) -> dict:
        return self._client._request(
            "GET",
            f"/api/v1/devices/{device_id}/proxy",
            response_model=dict,
        )

    def update_proxy(self, device_id: str, payload: dict) -> dict:
        return self._client._request(
            "PATCH",
            f"/api/v1/devices/{device_id}/proxy",
            json_body=payload,
            response_model=dict,
        )

    def test_proxy(self, payload: dict) -> dict:
        return self._client._request(
            "POST",
            "/api/v1/devices/proxy/test",
            json_body=payload,
            response_model=dict,
        )


__all__ = ["DevicesResource"]