"""Restart-safe Pull subscription consumer."""

from __future__ import annotations

import logging
import threading
import uuid
from collections.abc import Callable
from typing import Protocol

from .errors import (
    WazzapiAPIError,
    WazzapiCursorExpiredError,
    WazzapiPollerConflictError,
)
from .models.pull_subscriptions import PullEventEnvelope

logger = logging.getLogger(__name__)


class OffsetStore(Protocol):
    def load(self) -> int | None: ...

    def save(self, offset: int) -> None: ...


class PullSubscriptionConsumer:
    def __init__(
        self,
        *,
        client,
        subscription_id: str,
        token: str,
        offset_store: OffsetStore,
        on_event: Callable[[PullEventEnvelope], None],
        timeout: int = 50,
        limit: int = 100,
        poller_id: str | None = None,
    ) -> None:
        self._client = client
        self._subscription_id = subscription_id
        self._token = token
        self._offset_store = offset_store
        self._on_event = on_event
        self._timeout = timeout
        self._limit = limit
        self._poller_id = poller_id or str(uuid.uuid4())

    def consume_once(self) -> int | None:
        offset = self._offset_store.load()
        try:
            batch = self._client.pull_subscriptions.poll(
                self._subscription_id,
                self._token,
                offset=offset,
                limit=self._limit,
                timeout=self._timeout,
                poller_id=self._poller_id,
            )
        except WazzapiAPIError as exc:
            self._reraise_typed(exc)
            return offset
        for event in batch.events:
            self._on_event(event)
        self._offset_store.save(batch.next_offset)
        return batch.next_offset

    def run(self, stop_event: threading.Event | None = None) -> None:
        halt = stop_event or threading.Event()
        while not halt.is_set():
            try:
                self.consume_once()
            except WazzapiPollerConflictError:
                logger.warning("Pull poller conflict; retrying after backoff")
                halt.wait(2)
            except WazzapiCursorExpiredError:
                raise
            except WazzapiAPIError as exc:
                if exc.status_code == 429:
                    halt.wait(1)
                    continue
                if exc.status_code in {401, 404, 409}:
                    raise
                logger.exception("Pull poll failed; retrying")
                halt.wait(1)

    def _reraise_typed(self, exc: WazzapiAPIError) -> None:
        details = exc.details if isinstance(exc.details, dict) else {}
        code = details.get("code")
        if code == "cursor_expired":
            raise WazzapiCursorExpiredError(
                exc.status_code,
                details.get("message") or exc.message,
                details=details,
                response_text=exc.response_text,
            ) from exc
        if code == "poller_conflict":
            raise WazzapiPollerConflictError(
                exc.status_code,
                details.get("message") or exc.message,
                details=details,
                response_text=exc.response_text,
            ) from exc
        raise exc


class InMemoryOffsetStore:
    """Not durable. Prefer a database, file, or Redis-backed store."""

    def __init__(self) -> None:
        self._offset: int | None = None

    def load(self) -> int | None:
        return self._offset

    def save(self, offset: int) -> None:
        self._offset = offset


__all__ = [
    "InMemoryOffsetStore",
    "OffsetStore",
    "PullSubscriptionConsumer",
]
