"""Run Pull event consumption against api.wazzapi.com.

Usage (from hubs/wazzapi-py):

    export WAZZAPI_API_KEY='wz_live_...'
    uv run python examples/run_pull_events.py

Ctrl+C to stop. First run creates a subscription and writes
`.pull-session.json` (token is only returned once). Later runs reuse it.
Pass --once to poll a single batch and exit.

Do not commit `.pull-session.json` or `.pull-offset`.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

from wazzapi import WazzapiAPIError, WazzapiClient

SESSION_PATH = Path(".pull-session.json")
OFFSET_PATH = Path(".pull-offset")
# Full outbound catalog (webhook + Pull). There is no "*" wildcard.
EVENTS = [
    "message.received",
    "message.sent",
    "message.delivered",
    "message.read",
    "message.failed",
    "device.connected",
    "device.disconnected",
    "device.connection_failed",
]


class FileOffsetStore:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> int | None:
        if not self._path.exists():
            return None
        raw = self._path.read_text().strip()
        return int(raw) if raw else None

    def save(self, offset: int) -> None:
        self._path.write_text(str(offset))


def load_session() -> dict | None:
    if not SESSION_PATH.exists():
        return None
    return json.loads(SESSION_PATH.read_text())


def save_session(subscription_id: str, token: str) -> None:
    SESSION_PATH.write_text(
        json.dumps(
            {"subscription_id": subscription_id, "token": token},
            indent=2,
        )
        + "\n"
    )


def on_event(event) -> None:
    preview = event.data.get("content") or event.data.get("status") or ""
    print(
        f"{event.timestamp.isoformat()}  seq={event.sequence}  "
        f"{event.event_type}  {event.event_id}  {preview!r}",
        flush=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Long-poll WazzAPI Pull events")
    parser.add_argument(
        "--once",
        action="store_true",
        help="Poll one batch (long-poll up to --timeout seconds) and exit",
    )
    parser.add_argument("--timeout", type=int, default=50)
    parser.add_argument(
        "--fresh",
        action="store_true",
        help="Ignore .pull-session.json and create a new subscription",
    )
    args = parser.parse_args()

    api_key = os.environ.get("WAZZAPI_API_KEY", "").strip()
    if not api_key:
        print("Set WAZZAPI_API_KEY first.", file=sys.stderr)
        return 2

    with WazzapiClient(api_key=api_key) as client:
        session = None if args.fresh else load_session()
        if session and session.get("subscription_id") and session.get("token"):
            subscription_id = session["subscription_id"]
            token = session["token"]
            print(f"Reusing subscription {subscription_id}", flush=True)
            client.pull_subscriptions.update(
                subscription_id,
                {"subscribed_events": EVENTS},
            )
        else:
            created = client.pull_subscriptions.create(
                EVENTS,
                description="local pull example",
            )
            if not created.token:
                print("Create did not return a token.", file=sys.stderr)
                return 1
            subscription_id = created.id
            token = created.token
            save_session(subscription_id, token)
            print(f"Created subscription {subscription_id}", flush=True)
            print("Token saved to .pull-session.json (shown only this once).", flush=True)

        status = client.pull_subscriptions.get(subscription_id)
        print(
            f"cursor next_offset={status.next_offset} head={status.head_offset} "
            f"pending={status.pending_count} status={status.status}",
            flush=True,
        )
        print(
            f"Polling {EVENTS} (timeout={args.timeout}s).",
            flush=True,
        )
        print(
            "Empty is normal until a NEW event after this subscription's head. "
            "message.received = someone else texts the linked number. "
            "Sending from that WhatsApp app is fromMe and does not enqueue Pull. "
            "message.sent = send via the WazzAPI API/dashboard.",
            flush=True,
        )

        store = FileOffsetStore(OFFSET_PATH)

        def consume_with_heartbeat() -> int | None:
            offset = store.load()
            batch = client.pull_subscriptions.poll(
                subscription_id,
                token,
                offset=offset,
                timeout=args.timeout,
                poller_id="local-run-pull-events",
            )
            if batch.events:
                for event in batch.events:
                    on_event(event)
            else:
                print(
                    f"empty batch next_offset={batch.next_offset} "
                    f"(waiting for events; long-poll {args.timeout}s)",
                    flush=True,
                )
            store.save(batch.next_offset)
            return batch.next_offset

        try:
            if args.once:
                next_offset = consume_with_heartbeat()
                print(f"done next_offset={next_offset}", flush=True)
            else:
                while True:
                    consume_with_heartbeat()
        except KeyboardInterrupt:
            print("\nstopped", flush=True)
        except WazzapiAPIError as exc:
            print(f"{exc.status_code} {exc.message} {exc.details}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
