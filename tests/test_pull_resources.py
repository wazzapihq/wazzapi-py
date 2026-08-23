from __future__ import annotations

import json

import httpx

from wazzapi import WazzapiClient
from wazzapi.models import PullEventBatch, PullSubscriptionResponse, PullTokenResponse


def test_create_and_poll_use_expected_routes_and_timeout() -> None:
    seen: dict[str, object] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["method"] = request.method
        seen["url"] = str(request.url)
        seen["headers"] = dict(request.headers)
        seen["timeout"] = request.extensions.get("timeout")
        if request.method == "POST":
            return httpx.Response(
                201,
                json={
                    "id": "sub_1",
                    "subscribed_events": ["message.received"],
                    "is_active": True,
                    "status": "active",
                    "token": "wzpull_live_secret",
                    "token_prefix": "wzpull_live_se",
                    "next_offset": 0,
                    "head_offset": 0,
                    "earliest_offset": 0,
                    "pending_count": 0,
                    "created_at": "2026-08-23T00:00:00Z",
                    "updated_at": "2026-08-23T00:00:00Z",
                },
            )
        return httpx.Response(
            200,
            json={"events": [], "next_offset": 0, "has_more": False},
        )

    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", api_key="org-key", transport=transport) as client:
        created = client.pull_subscriptions.create(["message.received"], description="crm")
        assert isinstance(created, PullSubscriptionResponse)
        assert created.token == "wzpull_live_secret"

        batch = client.pull_subscriptions.poll(
            "sub_1",
            "wzpull_live_secret",
            offset=0,
            timeout=60,
            poller_id="worker-1",
        )
        assert isinstance(batch, PullEventBatch)
        assert seen["method"] == "GET"
        assert "/api/v1/pull/subscriptions/sub_1/events" in str(seen["url"])
        headers = seen["headers"]
        assert isinstance(headers, dict)
        assert headers["authorization"] == "Bearer wzpull_live_secret"
        assert headers["x-wazzapi-poller-id"] == "worker-1"
        timeout = seen["timeout"]
        assert isinstance(timeout, dict)
        assert timeout.get("timeout") == 70 or timeout.get("read") == 70 or 70 in timeout.values()


def test_rotate_token_parses_one_time_secret() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "id": "sub_1",
                "token": "wzpull_live_rotated",
                "token_prefix": "wzpull_live_ro",
            },
        )

    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", api_key="org-key", transport=transport) as client:
        rotated = client.pull_subscriptions.rotate_token("sub_1")
        assert isinstance(rotated, PullTokenResponse)
        assert rotated.token == "wzpull_live_rotated"
