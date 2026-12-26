from __future__ import annotations

from datetime import datetime
from typing import Literal

from .base import WazzapiModel

MessageWebhookEvent = Literal[
    "message.received",
    "message.sent",
    "message.delivered",
    "message.read",
    "message.failed",
]
ReactionWebhookEvent = Literal["message.reaction"]
DeviceWebhookEvent = Literal[
    "device.connected",
    "device.disconnected",
    "device.connection_failed",
]
WebhookEvent = MessageWebhookEvent | ReactionWebhookEvent | DeviceWebhookEvent


class PublicWebhookMessageData(WazzapiModel):
    message_id: str
    whatsapp_message_id: str | None = None
    phone_number: str
    account_name: str | None = None
    status: str
    direction: str
    message_type: str
    content: str | None = None
    conversation_id: str | None = None
    media_type: str | None = None
    media_url: str | None = None
    media_filename: str | None = None
    media_mimetype: str | None = None
    payload: dict | None = None
    sender_name: str | None = None
    source: str | None = None
    chat_type: str | None = None
    group_jid: str | None = None
    group_name: str | None = None
    reply_to_message_id: str | None = None
    reply_to_whatsapp_id: str | None = None
    quote_preview: str | None = None
    quote_message_type: str | None = None
    quote_sender_label: str | None = None
    created_at: datetime | None = None
    message: dict | None = None
    failure_reason: str | None = None
    reason: str | None = None
    sent_at: datetime | None = None
    delivered_at: datetime | None = None
    read_at: datetime | None = None
    failed_at: datetime | None = None
    whatsapp_account_id: str
    campaign_id: str | None = None
    batch_id: str | None = None


class PublicWebhookReactionData(WazzapiModel):
    device_id: str
    whatsapp_account_id: str
    account_name: str | None = None
    conversation_id: str | None = None
    chat_jid: str | None = None
    chat_type: str | None = None
    group_jid: str | None = None
    sender: str
    phone_number: str | None = None
    sender_lid: str | None = None
    phone_resolved: bool | None = None
    sender_name: str | None = None
    target_message_id: str | None = None
    target_whatsapp_message_id: str | None = None
    target_direction: str | None = None
    reaction_message_id: str | None = None
    emoji: str
    action: Literal["added", "removed"]
    timestamp: datetime


class PublicWebhookDeviceData(WazzapiModel):
    message_id: str
    whatsapp_message_id: str | None = None
    phone_number: str
    account_name: str | None = None
    status: str
    direction: str
    message_type: str
    failure_reason: str | None = None
    reason: str | None = None
    sent_at: datetime | None = None
    delivered_at: datetime | None = None
    read_at: datetime | None = None
    failed_at: datetime | None = None
    whatsapp_account_id: str
    campaign_id: str | None = None
    batch_id: str | None = None


class PublicMessageWebhook(WazzapiModel):
    id: str
    event_type: MessageWebhookEvent
    timestamp: datetime
    organization_id: str
    webhook_id: str
    data: PublicWebhookMessageData
    schema_version: int | None = None
    event_id: str | None = None
    sequence: int | None = None
    pull_subscription_id: str | None = None


class PublicReactionWebhook(WazzapiModel):
    id: str
    event_type: ReactionWebhookEvent
    timestamp: datetime
    organization_id: str
    webhook_id: str
    data: PublicWebhookReactionData
    schema_version: int | None = None
    event_id: str | None = None
    sequence: int | None = None
    pull_subscription_id: str | None = None


class PublicDeviceWebhook(WazzapiModel):
    id: str
    event_type: DeviceWebhookEvent
    timestamp: datetime
    organization_id: str
    webhook_id: str
    data: PublicWebhookDeviceData
    schema_version: int | None = None
    event_id: str | None = None
    sequence: int | None = None
    pull_subscription_id: str | None = None


WebhookPayload = PublicMessageWebhook | PublicReactionWebhook | PublicDeviceWebhook


__all__ = [
    "DeviceWebhookEvent",
    "MessageWebhookEvent",
    "PublicDeviceWebhook",
    "PublicMessageWebhook",
    "PublicReactionWebhook",
    "PublicWebhookDeviceData",
    "PublicWebhookMessageData",
    "PublicWebhookReactionData",
    "ReactionWebhookEvent",
    "WebhookEvent",
    "WebhookPayload",
]
