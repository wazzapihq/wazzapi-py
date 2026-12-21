from __future__ import annotations

from datetime import datetime

from .base import WazzapiModel


class WebhookCreateRequest(WazzapiModel):
    url: str
    subscribed_events: list[str]
    secret: str | None = None
    description: str | None = None


class WebhookUpdateRequest(WazzapiModel):
    url: str | None = None
    subscribed_events: list[str] | None = None
    is_active: bool | None = None
    description: str | None = None


class WebhookResponse(WazzapiModel):
    id: str
    url: str
    secret_prefix: str
    subscribed_events: list[str]
    is_active: bool
    status: str
    failure_count: int
    last_success_at: datetime | None = None
    last_failure_at: datetime | None = None
    description: str | None = None
    created_at: datetime
    updated_at: datetime


class WebhookListItem(WazzapiModel):
    id: str
    url: str
    subscribed_events: list[str]
    is_active: bool
    status: str
    failure_count: int
    last_success_at: datetime | None = None
    last_failure_at: datetime | None = None
    description: str | None = None
    created_at: datetime


class WebhookListResponse(WazzapiModel):
    webhooks: list[WebhookListItem]
    total: int


class WebhookEventListItem(WazzapiModel):
    id: str
    event_type: str
    status: str
    retry_count: int
    response_code: int | None = None
    error_message: str | None = None
    created_at: datetime
    delivered_at: datetime | None = None


class WebhookEventListResponse(WazzapiModel):
    events: list[WebhookEventListItem]
    total: int


class PingWebhookResponse(WazzapiModel):
    success: bool
    status_code: int | None = None
    response_time_ms: float | None = None
    error: str | None = None


__all__ = [
    "PingWebhookResponse",
    "WebhookCreateRequest",
    "WebhookEventListItem",
    "WebhookEventListResponse",
    "WebhookListItem",
    "WebhookListResponse",
    "WebhookResponse",
    "WebhookUpdateRequest",
]
