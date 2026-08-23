from __future__ import annotations

import uuid
from typing import Any

from .. import models
from .base import BaseResource


class PullSubscriptionsResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
    ) -> models.PullSubscriptionListResponse:
        return self._client._request(
            "GET",
            "/api/v1/pull/subscriptions",
            params={"limit": limit, "offset": offset},
            response_model=models.PullSubscriptionListResponse,
        )

    def create(
        self,
        subscribed_events: list[str],
        description: str | None = None,
    ) -> models.PullSubscriptionResponse:
        return self._client._request(
            "POST",
            "/api/v1/pull/subscriptions",
            json_body={
                "subscribed_events": subscribed_events,
                "description": description,
            },
            response_model=models.PullSubscriptionResponse,
        )

    def get(self, subscription_id: str) -> models.PullSubscriptionResponse:
        return self._client._request(
            "GET",
            f"/api/v1/pull/subscriptions/{subscription_id}",
            response_model=models.PullSubscriptionResponse,
        )

    def update(
        self,
        subscription_id: str,
        payload: models.PullSubscriptionUpdateRequest | dict[str, Any],
    ) -> models.PullSubscriptionResponse:
        return self._client._request(
            "PATCH",
            f"/api/v1/pull/subscriptions/{subscription_id}",
            json_body=payload,
            response_model=models.PullSubscriptionResponse,
        )

    def rotate_token(self, subscription_id: str) -> models.PullTokenResponse:
        return self._client._request(
            "POST",
            f"/api/v1/pull/subscriptions/{subscription_id}/token",
            response_model=models.PullTokenResponse,
        )

    def delete(self, subscription_id: str) -> None:
        self._client._request("DELETE", f"/api/v1/pull/subscriptions/{subscription_id}")
        return None

    def poll(
        self,
        subscription_id: str,
        token: str,
        *,
        offset: int | None = None,
        limit: int = 100,
        timeout: int = 0,
        poller_id: str | None = None,
    ) -> models.PullEventBatch:
        transport_timeout = timeout + 10
        return self._client._request(
            "GET",
            f"/api/v1/pull/subscriptions/{subscription_id}/events",
            params={"offset": offset, "limit": limit, "timeout": timeout},
            headers={
                "Authorization": token
                if token.lower().startswith("bearer ")
                else f"Bearer {token}",
                "X-Wazzapi-Poller-ID": poller_id or str(uuid.uuid4()),
            },
            timeout=transport_timeout,
            response_model=models.PullEventBatch,
        )

    def skip(self, subscription_id: str, sequence: int, reason: str) -> models.PullSubscriptionResponse:
        return self._client._request(
            "POST",
            f"/api/v1/pull/subscriptions/{subscription_id}/events/{sequence}/skip",
            json_body={"reason": reason},
            response_model=models.PullSubscriptionResponse,
        )


__all__ = ["PullSubscriptionsResource"]
