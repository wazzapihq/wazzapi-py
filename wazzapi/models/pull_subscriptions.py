from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import WazzapiModel


class PullSubscriptionCreateRequest(WazzapiModel):
    subscribed_events: list[str]
    description: str | None = None


class PullSubscriptionUpdateRequest(WazzapiModel):
    subscribed_events: list[str] | None = None
    description: str | None = None
    is_active: bool | None = None


class PullSkipRequest(WazzapiModel):
    reason: str


class PullSubscriptionListItem(WazzapiModel):
    id: str
    subscribed_events: list[str]
    is_active: bool
    status: str
    token_prefix: str
    next_offset: int
    head_offset: int
    earliest_offset: int
    pending_count: int
    last_poll_at: datetime | None = None
    description: str | None = None
    created_at: datetime
    updated_at: datetime


class PullSubscriptionResponse(PullSubscriptionListItem):
    token: str | None = None


class PullSubscriptionListResponse(WazzapiModel):
    subscriptions: list[PullSubscriptionListItem]
    total: int


class PullTokenResponse(WazzapiModel):
    id: str
    token: str
    token_prefix: str


class PullEventEnvelope(WazzapiModel):
    schema_version: int
    id: str
    event_id: str
    event_type: str
    timestamp: datetime
    organization_id: str
    pull_subscription_id: str
    sequence: int
    data: dict[str, Any]


class PullEventBatch(WazzapiModel):
    events: list[PullEventEnvelope]
    next_offset: int
    has_more: bool


__all__ = [
    "PullEventBatch",
    "PullEventEnvelope",
    "PullSkipRequest",
    "PullSubscriptionCreateRequest",
    "PullSubscriptionListItem",
    "PullSubscriptionListResponse",
    "PullSubscriptionResponse",
    "PullSubscriptionUpdateRequest",
    "PullTokenResponse",
]
