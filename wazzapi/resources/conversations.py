from __future__ import annotations

from typing import Any

from .. import models
from .base import BaseResource


class ConversationsResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        status: str | None = None,
        whatsapp_account_id: str | None = None,
        assignee_user_id: str | None = None,
        search: str | None = None,
        pinned: bool | None = None,
        chat_group_id: str | None = None,
        label_id: str | None = None,
        archived: bool | None = None,
        unread: bool | None = None,
        is_group: bool | None = None,
    ) -> models.ConversationListResponse:
        return self._client._request(
            "GET",
            "/api/v1/conversations",
            params={
                "limit": limit,
                "cursor": cursor,
                "status": status,
                "whatsapp_account_id": whatsapp_account_id,
                "assignee_user_id": assignee_user_id,
                "search": search,
                "pinned": pinned,
                "chat_group_id": chat_group_id,
                "label_id": label_id,
                "archived": archived,
                "unread": unread,
                "is_group": is_group,
            },
            response_model=models.ConversationListResponse,
        )

    def get(self, conversation_id: str) -> models.ConversationItem:
        return self._client._request(
            "GET",
            f"/api/v1/conversations/{conversation_id}",
            response_model=models.ConversationItem,
        )

    def update(
        self,
        conversation_id: str,
        payload: models.ConversationUpdateRequest | dict[str, Any],
    ) -> models.ConversationItem:
        return self._client._request(
            "PATCH",
            f"/api/v1/conversations/{conversation_id}",
            json_body=payload,
            response_model=models.ConversationItem,
        )

    def list_messages(
        self,
        conversation_id: str,
        *,
        limit: int | None = None,
        cursor: str | None = None,
        direction: str | None = None,
    ) -> models.ConversationMessageListResponse:
        return self._client._request(
            "GET",
            f"/api/v1/conversations/{conversation_id}/messages",
            params={"limit": limit, "cursor": cursor, "direction": direction},
            response_model=models.ConversationMessageListResponse,
        )

    def search_messages(
        self,
        conversation_id: str,
        *,
        q: str,
        limit: int | None = None,
    ) -> models.ConversationMessageSearchResponse:
        return self._client._request(
            "GET",
            f"/api/v1/conversations/{conversation_id}/messages/search",
            params={"q": q, "limit": limit},
            response_model=models.ConversationMessageSearchResponse,
        )

    def clear_messages(self, conversation_id: str) -> models.ConversationClearResponse:
        return self._client._request(
            "DELETE",
            f"/api/v1/conversations/{conversation_id}/messages",
            response_model=models.ConversationClearResponse,
        )

    def delete(self, conversation_id: str) -> models.ConversationDeleteResponse:
        return self._client._request(
            "DELETE",
            f"/api/v1/conversations/{conversation_id}",
            response_model=models.ConversationDeleteResponse,
        )

    def reply(
        self,
        conversation_id: str,
        payload: models.ConversationReplyRequest | dict[str, Any],
    ) -> models.ConversationReplyResponse:
        return self._client._request(
            "POST",
            f"/api/v1/conversations/{conversation_id}/reply",
            json_body=payload,
            response_model=models.ConversationReplyResponse,
        )


__all__ = ["ConversationsResource"]
