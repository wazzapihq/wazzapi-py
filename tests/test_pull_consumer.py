from __future__ import annotations

import json

import httpx
import pytest

from wazzapi import (
    PullSubscriptionConsumer,
    WazzapiClient,
    WazzapiCursorExpiredError,
)


class FileLikeStore:
    def __init__(self) -> None:
        self.value: int | None = None

    def load(self) -> int | None:
        return self.value

    def save(self, offset: int) -> None:
        self.value = offset


def test_consumer_saves_offset_only_after_all_callbacks() -> None:
    calls: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            200,
            json={
                "events": [
                    {
                        "schema_version": 1,
                        "id": "d1",
                        "event_id": "evt_aaa",
                        "event_type": "message.received",
                        "timestamp": "2026-08-23T00:00:00Z",
                        "organization_id": "org",
                        "pull_subscription_id": "sub_1",
                        "sequence": 1,
                        "data": {},
                    },
                    {
                        "schema_version": 1,
                        "id": "d2",
                        "event_id": "evt_bbb",
                        "event_type": "message.received",
                        "timestamp": "2026-08-23T00:00:01Z",
                        "organization_id": "org",
                        "pull_subscription_id": "sub_1",
                        "sequence": 2,
                        "data": {},
                    },
                ],
                "next_offset": 3,
                "has_more": False,
            },
        )

    store = FileLikeStore()
    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", transport=transport) as client:
        def on_event(event) -> None:
            calls.append(event.sequence)
            if event.sequence == 2:
                raise RuntimeError("boom")

        consumer = PullSubscriptionConsumer(
            client=client,
            subscription_id="sub_1",
            token="wzpull_live_x",
            offset_store=store,
            on_event=on_event,
            timeout=5,
        )
        with pytest.raises(RuntimeError):
            consumer.consume_once()
    assert calls == [1, 2]
    assert store.value is None


def test_consumer_raises_typed_cursor_expired() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            410,
            json={
                "detail": {
                    "code": "cursor_expired",
                    "message": "The requested offset is older than the retained Pull backlog.",
                    "earliest_offset": 200,
                    "current_offset": 240,
                }
            },
        )

    store = FileLikeStore()
    transport = httpx.MockTransport(handler)
    with WazzapiClient(base_url="https://api.example.com", transport=transport) as client:
        consumer = PullSubscriptionConsumer(
            client=client,
            subscription_id="sub_1",
            token="wzpull_live_x",
            offset_store=store,
            on_event=lambda event: None,
        )
        with pytest.raises(WazzapiCursorExpiredError):
            consumer.consume_once()
    assert store.value is None
