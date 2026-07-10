from __future__ import annotations

from typing import Any

from .. import models
from .base import BaseResource


class ConversationsResource(BaseResource):
    def list(
        self,
        *,
        limit: int | None = None,
        offset: int | None = None,
        status: str | None = None,
        whatsapp_account_id: str | None = None,
        assignee_user_id: str | None = None,
        search: str | None = None,
    ) -> models.ConversationListResponse:
        return self._client._request(
            "GET",
            "/api/v1/conversations",
            params={
                "limit": limit,
                "offset": offset,
                "status": status,
                "whatsapp_account_id": whatsapp_account_id,
                "assignee_user_id": assignee_user_id,
                "search": search,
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
        offset: int | None = None,
    ) -> models.ConversationMessageListResponse:
        return self._client._request(
            "GET",
            f"/api/v1/conversations/{conversation_id}/messages",
            params={"limit": limit, "offset": offset},
            response_model=models.ConversationMessageListResponse,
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
