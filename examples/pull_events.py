"""Long-poll Pull events with a durable offset store.

Replace FileOffsetStore with a database or Redis-backed store in production.
An in-memory integer is not durable across process restarts.
"""

from __future__ import annotations

from pathlib import Path

from wazzapi import PullSubscriptionConsumer, WazzapiClient


class FileOffsetStore:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> int | None:
        if not self._path.exists():
            return None
        return int(self._path.read_text().strip() or "0")

    def save(self, offset: int) -> None:
        self._path.write_text(str(offset))


def process_event_idempotently(event) -> None:
    # Deduplicate by event.event_id in your own store.
    print(event.sequence, event.event_id, event.event_type)


if __name__ == "__main__":
    store = FileOffsetStore(Path(".pull-offset"))
    with WazzapiClient(api_key="org-management-key") as client:
        created = client.pull_subscriptions.create(
            [
                "message.received",
                "message.sent",
                "message.delivered",
                "message.read",
                "message.failed",
                "device.connected",
                "device.disconnected",
                "device.connection_failed",
            ],
            description="private CRM consumer",
        )
        token = created.token  # visible once; store this securely
        consumer = PullSubscriptionConsumer(
            client=client,
            subscription_id=created.id,
            token=token,
            offset_store=store,
            on_event=process_event_idempotently,
            timeout=50,
        )
        consumer.run()
