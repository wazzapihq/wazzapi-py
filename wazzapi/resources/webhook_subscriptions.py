from __future__ import annotations

from typing import Any

from .. import models
from .base import BaseResource


class WebhookSubscriptionsResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        active_only: bool | None = None,
    ) -> models.WebhookListResponse:
        return self._client._request(
            "GET",
            "/api/v1/webhooks/subscriptions",
            params={"limit": limit, "offset": offset, "active_only": active_only},
            response_model=models.WebhookListResponse,
        )

    def create(
        self,
        payload: models.WebhookCreateRequest | dict[str, Any],
    ) -> models.WebhookResponse:
        return self._client._request(
            "POST",
            "/api/v1/webhooks/subscriptions",
            json_body=payload,
            response_model=models.WebhookResponse,
        )

    def get(self, webhook_id: str) -> models.WebhookResponse:
        return self._client._request(
            "GET",
            f"/api/v1/webhooks/subscriptions/{webhook_id}",
            response_model=models.WebhookResponse,
        )

    def update(
        self,
        webhook_id: str,
        payload: models.WebhookUpdateRequest | dict[str, Any],
    ) -> models.WebhookResponse:
        return self._client._request(
            "PATCH",
            f"/api/v1/webhooks/subscriptions/{webhook_id}",
            json_body=payload,
            response_model=models.WebhookResponse,
        )

    def delete(self, webhook_id: str) -> None:
        self._client._request("DELETE", f"/api/v1/webhooks/subscriptions/{webhook_id}")
        return None

    def list_events(
        self,
        webhook_id: str,
        *,
        limit: int | None = None,
        offset: int | None = None,
    ) -> models.WebhookEventListResponse:
        return self._client._request(
            "GET",
            f"/api/v1/webhooks/subscriptions/{webhook_id}/events",
            params={"limit": limit, "offset": offset},
            response_model=models.WebhookEventListResponse,
        )

    def ping(self, webhook_id: str) -> models.PingWebhookResponse:
        return self._client._request(
            "POST",
            f"/api/v1/webhooks/subscriptions/{webhook_id}/ping",
            response_model=models.PingWebhookResponse,
        )


__all__ = ["WebhookSubscriptionsResource"]
