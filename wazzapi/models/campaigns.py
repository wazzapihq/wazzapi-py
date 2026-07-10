from __future__ import annotations

from datetime import datetime
from typing import Any

from .base import WazzapiModel


class CampaignCreateRequest(WazzapiModel):
    name: str
    whatsapp_account_id: str
    recipient_type: str
    description: str | None = None
    template_id: str | None = None
    message_type: str = "text"
    custom_message: str | None = None
    message_payload: dict[str, Any] | None = None
    recipient_group_ids: list[str] | None = None
    recipient_contact_ids: list[str] | None = None
    scheduled_for: datetime | None = None


class CampaignUpdateRequest(WazzapiModel):
    name: str | None = None
    description: str | None = None
    template_id: str | None = None
    message_type: str | None = None
    custom_message: str | None = None
    message_payload: dict[str, Any] | None = None
    recipient_type: str | None = None
    recipient_group_ids: list[str] | None = None
    recipient_contact_ids: list[str] | None = None
    scheduled_for: datetime | None = None


class CampaignItem(WazzapiModel):
    id: str
    name: str
    status: str
    recipient_type: str
    total_recipients: int
    messages_sent: int
    messages_delivered: int
    messages_failed: int
    whatsapp_account_id: str
    message_type: str = "text"
    recipient_contact_ids: list[str] | None = None
    scheduled_for: str | None = None
    created_at: str


class CampaignListResponse(WazzapiModel):
    items: list[CampaignItem]
    total: int
    limit: int
    offset: int


class CampaignResponse(WazzapiModel):
    id: str
    name: str
    status: str
    description: str | None = None
    whatsapp_account_id: str
    template_id: str | None = None
    message_type: str = "text"
    custom_message: str | None = None
    message_payload: dict[str, Any] | None = None
    recipient_type: str
    recipient_group_ids: list[str] | None = None
    recipient_contact_ids: list[str] | None = None
    total_recipients: int = 0
    messages_sent: int = 0
    messages_delivered: int = 0
    messages_failed: int = 0
    scheduled_for: str | None = None
    created_at: str | None = None
    updated_at: str | None = None


class CampaignActionResponse(WazzapiModel):
    success: bool
    campaign_id: str
    status: str


class CampaignExecuteResponse(WazzapiModel):
    success: bool
    campaign_id: str
    status: str
    total_recipients: int
    job_id: str | None = None


__all__ = [
    "CampaignActionResponse",
    "CampaignCreateRequest",
    "CampaignExecuteResponse",
    "CampaignItem",
    "CampaignListResponse",
    "CampaignResponse",
    "CampaignUpdateRequest",
]
