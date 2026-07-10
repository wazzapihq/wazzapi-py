from __future__ import annotations

from datetime import datetime

from .base import WazzapiModel


class ConversationItem(WazzapiModel):
    id: str
    whatsapp_account_id: str
    contact_id: str | None = None
    phone_number: str
    status: str
    assignee_user_id: str | None = None
    subject: str | None = None
    last_message_preview: str | None = None
    last_message_at: datetime | None = None
    last_inbound_at: datetime | None = None
    last_outbound_at: datetime | None = None
    unread_count: int
    created_at: datetime
    updated_at: datetime


class ConversationListResponse(WazzapiModel):
    conversations: list[ConversationItem]
    total: int
    limit: int
    offset: int


class ConversationUpdateRequest(WazzapiModel):
    status: str | None = None
    assignee_user_id: str | None = None
    clear_assignee: bool = False
    mark_read: bool = False


class ConversationMessageItem(WazzapiModel):
    id: str
    direction: str
    content: str
    status: str
    message_type: str
    phone_number: str
    media_type: str | None = None
    media_url: str | None = None
    media_filename: str | None = None
    media_mimetype: str | None = None
    whatsapp_message_id: str | None = None
    created_at: datetime
    sent_at: datetime | None = None
    delivered_at: datetime | None = None
    read_at: datetime | None = None


class ConversationMessageListResponse(WazzapiModel):
    messages: list[ConversationMessageItem]
    total: int
    limit: int
    offset: int


class ConversationReplyRequest(WazzapiModel):
    content: str | None = None
    caption: str | None = None
    message_type: str = "text"
    media_url: str | None = None
    media_base64: str | None = None
    media_type: str | None = None
    filename: str | None = None
    mimetype: str | None = None
    whatsapp_account_id: str | None = None


class ConversationReplyResponse(WazzapiModel):
    success: bool
    message_id: str
    conversation_id: str
    status: str
    message_type: str = "text"


__all__ = [
    "ConversationItem",
    "ConversationListResponse",
    "ConversationMessageItem",
    "ConversationMessageListResponse",
    "ConversationReplyRequest",
    "ConversationReplyResponse",
    "ConversationUpdateRequest",
]
