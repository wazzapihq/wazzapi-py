from __future__ import annotations

import json

import httpx

from wazzapi import (
    ConversationClearResponse,
    ConversationDeleteResponse,
    ConversationListResponse,
    ConversationMessageListResponse,
    ConversationMessageSearchResponse,
    ConversationReplyResponse,
    WazzapiClient,
)


def _sample_conversation() -> dict[str, object]:
    return {
        "id": "conv_1",
        "whatsapp_account_id": "acc_1",
        "contact_id": "contact_1",
        "remote_jid": "6281234567890@s.whatsapp.net",
        "phone_number": "6281234567890",
        "is_group": False,
        "status": "open",
        "unread_count": 2,
        "archived": False,
        "marked_unread": False,
        "pinned": True,
        "labels": [{"id": "lbl_1", "name": "VIP", "color": "#22c55e"}],
        "created_at": "2026-12-17T00:00:00Z",
        "updated_at": "2026-12-17T01:00:00Z",
    }


def _sample_message() -> dict[str, object]:
    return {
        "id": "msg_1",
        "direction": "inbound",
        "content": "Hello",
        "status": "received",
        "message_type": "text",
        "phone_number": "6281234567890",
        "quote_delivered": True,
        "created_at": "2026-12-17T01:00:00Z",
    }


def test_list_conversations_uses_keyset_pagination() -> None:
    seen: dict[str, object] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["url"] = str(request.url)
        return httpx.Response(
            200,
            json={
                "conversations": [_sample_conversation()],
                "next_cursor": "cursor_2",
                "has_more": True,
                "limit": 25,
                "archived_count": 3,
            },
        )

    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", api_key="org-key", transport=transport) as client:
        res = client.conversations.list(
            limit=25,
            cursor="cursor_1",
            archived=False,
            unread=True,
            is_group=False,
            pinned=True,
        )
        assert isinstance(res, ConversationListResponse)
        assert res.next_cursor == "cursor_2"
        assert res.has_more is True
        assert res.archived_count == 3
        assert res.conversations[0].pinned is True
        assert res.conversations[0].labels[0].name == "VIP"
        url = str(seen["url"])
        assert "cursor=cursor_1" in url
        assert "archived=false" in url
        assert "unread=true" in url
        assert "is_group=false" in url
        assert "pinned=true" in url


def test_list_search_clear_delete_and_reply_conversations() -> None:
    requests: list[tuple[str, str, dict[str, object] | None]] = []

    def handler(request: httpx.Request) -> httpx.Response:
        body = json.loads(request.content.decode()) if request.content else None
        requests.append((request.method, str(request.url), body))
        path = request.url.path
        if request.method == "GET" and path.endswith("/messages"):
            return httpx.Response(
                200,
                json={
                    "messages": [_sample_message()],
                    "next_cursor": "msg_0",
                    "has_more": True,
                    "limit": 50,
                    "has_more_older": True,
                    "has_more_newer": False,
                    "older_cursor": "msg_0",
                    "newer_cursor": "msg_1",
                },
            )
        if request.method == "GET" and path.endswith("/messages/search"):
            return httpx.Response(
                200,
                json={
                    "messages": [
                        {
                            "message_id": "msg_1",
                            "snippet": "Hello world",
                            "match_ranges": [[0, 5]],
                            "direction": "inbound",
                            "created_at": "2026-12-17T01:00:00Z",
                            "message_type": "text",
                        }
                    ],
                    "limit": 20,
                },
            )
        if request.method == "POST" and path.endswith("/reply"):
            return httpx.Response(
                200,
                json={
                    "success": True,
                    "message_id": "msg_2",
                    "conversation_id": "conv_1",
                    "status": "queued",
                    "message_type": "image",
                    "quote_delivered": True,
                },
            )
        if request.method == "DELETE" and path.endswith("/messages"):
            return httpx.Response(
                200,
                json={"success": True, "conversation_id": "conv_1", "deleted_messages": 12},
            )
        if request.method == "DELETE" and path.endswith("/conv_1"):
            return httpx.Response(
                200,
                json={"success": True, "conversation_id": "conv_1", "deleted_messages": 12},
            )
        raise AssertionError(f"Unexpected request: {request.method} {request.url}")

    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", api_key="org-key", transport=transport) as client:
        msgs = client.conversations.list_messages("conv_1", limit=50, cursor="msg_1", direction="around")
        assert isinstance(msgs, ConversationMessageListResponse)
        assert msgs.has_more is True
        assert msgs.older_cursor == "msg_0"
        assert msgs.newer_cursor == "msg_1"
        assert "direction=around" in requests[0][1]

        found = client.conversations.search_messages("conv_1", q="Hello", limit=20)
        assert isinstance(found, ConversationMessageSearchResponse)
        assert found.messages[0].message_id == "msg_1"
        assert "q=Hello" in requests[1][1]

        replied = client.conversations.reply(
            "conv_1",
            {
                "message_type": "image",
                "media_upload_id": "upl_1",
                "reply_to_message_id": "msg_1",
            },
        )
        assert isinstance(replied, ConversationReplyResponse)
        assert replied.quote_delivered is True

        cleared = client.conversations.clear_messages("conv_1")
        assert isinstance(cleared, ConversationClearResponse)
        assert cleared.deleted_messages == 12

        deleted = client.conversations.delete("conv_1")
        assert isinstance(deleted, ConversationDeleteResponse)
        assert deleted.deleted_messages == 12
