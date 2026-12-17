from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import Field

from .base import WazzapiModel


class ConversationLabelItem(WazzapiModel):
    id: str
    name: str
    color: str | None = None


class ConversationItem(WazzapiModel):
    id: str
    whatsapp_account_id: str
    contact_id: str | None = None
    remote_jid: str | None = None
    phone_number: str | None = None
    is_group: bool = False
    group_subject: str | None = None
    status: str
    assignee_user_id: str | None = None
    agent_paused: bool = False
    subject: str | None = None
    last_message_preview: str | None = None
    last_message_at: datetime | None = None
    last_inbound_at: datetime | None = None
    last_outbound_at: datetime | None = None
    unread_count: int
    archived: bool = False
    archived_at: datetime | None = None
    muted_until: datetime | None = None
    marked_unread: bool = False
    created_at: datetime
    updated_at: datetime
    contact_name: str | None = None
    contact_whatsapp_name: str | None = None
    contact_profile_picture_url: str | None = None
    display_name: str | None = None
    pinned: bool = False
    chat_group_id: str | None = None
    labels: list[ConversationLabelItem] = Field(default_factory=list)


class ConversationListResponse(WazzapiModel):
    conversations: list[ConversationItem]
    next_cursor: str | None = None
    has_more: bool = False
    limit: int
    archived_count: int | None = None


class ConversationUpdateRequest(WazzapiModel):
    status: str | None = None
    assignee_user_id: str | None = None
    clear_assignee: bool = False
    mark_read: bool = False
    archived: bool | None = None
    muted_until: datetime | str | None = None
    marked_unread: bool | None = None
    agent_paused: bool | None = None
    pinned: bool | None = None
    chat_group_id: str | None = None
    clear_chat_group: bool = False
    label_ids: list[str] | None = None
    contact_id: str | None = None


class ConversationMessageItem(WazzapiModel):
    id: str
    direction: str
    content: str
    status: str
    message_type: str
    phone_number: str
    source: str | None = None
    media_type: str | None = None
    media_url: str | None = None
    media_filename: str | None = None
    media_mimetype: str | None = None
    whatsapp_message_id: str | None = None
    payload: dict[str, Any] | None = None
    sender_name: str | None = None
    chat_type: str = "individual"
    group_jid: str | None = None
    group_name: str | None = None
    created_at: datetime
    sent_at: datetime | None = None
    delivered_at: datetime | None = None
    read_at: datetime | None = None
    reply_to_message_id: str | None = None
    reply_to_whatsapp_id: str | None = None
    quote_preview: str | None = None
    quote_message_type: str | None = None
    quote_sender_label: str | None = None
    quote_delivered: bool | None = None
    starred_at: datetime | None = None
    reactions: dict[str, Any] | None = None
    deleted_at: datetime | None = None
    edited_at: datetime | None = None


class ConversationMessageListResponse(WazzapiModel):
    messages: list[ConversationMessageItem]
    next_cursor: str | None = None
    has_more: bool = False
    limit: int
    has_more_older: bool | None = None
    has_more_newer: bool | None = None
    older_cursor: str | None = None
    newer_cursor: str | None = None


class ConversationMessageSearchHit(WazzapiModel):
    message_id: str
    snippet: str
    match_ranges: list[list[int]] = Field(default_factory=list)
    direction: str
    created_at: datetime
    message_type: str


class ConversationMessageSearchResponse(WazzapiModel):
    messages: list[ConversationMessageSearchHit]
    limit: int


class ConversationReplyRequest(WazzapiModel):
    content: str | None = None
    caption: str | None = None
    message_type: str = "text"
    media_url: str | None = None
    media_base64: str | None = None
    media_upload_id: str | None = None
    media_type: str | None = None
    filename: str | None = None
    mimetype: str | None = None
    whatsapp_account_id: str | None = None
    reply_to_message_id: str | None = None
    reply_to_whatsapp_id: str | None = None


class ConversationReplyResponse(WazzapiModel):
    success: bool
    message_id: str
    conversation_id: str
    status: str
    message_type: str = "text"
    quote_delivered: bool | None = None


class ConversationClearResponse(WazzapiModel):
    success: bool = True
    conversation_id: str
    deleted_messages: int


class ConversationDeleteResponse(WazzapiModel):
    success: bool = True
    conversation_id: str
    deleted_messages: int


__all__ = [
    "ConversationClearResponse",
    "ConversationDeleteResponse",
    "ConversationItem",
    "ConversationLabelItem",
    "ConversationListResponse",
    "ConversationMessageItem",
    "ConversationMessageListResponse",
    "ConversationMessageSearchHit",
    "ConversationMessageSearchResponse",
    "ConversationReplyRequest",
    "ConversationReplyResponse",
    "ConversationUpdateRequest",
]
