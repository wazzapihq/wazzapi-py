"""Regression tests for response shapes that the API sends.

Each payload uses the field types from the public OpenAPI schema. A model
that disagrees with the API raises a ValidationError on real responses.
"""

from __future__ import annotations

import httpx

from wazzapi import WazzapiClient


def _client(payload: dict) -> WazzapiClient:
    return WazzapiClient(
        api_key="test",
        transport=httpx.MockTransport(lambda request: httpx.Response(200, json=payload)),
    )


def test_contact_source_details_is_a_string() -> None:
    contact = _client(
        {
            "id": "c1",
            "phone_number": "+6281234567890",
            "source": "whatsapp_sync",
            "source_details": "Synced from Primary Device",
            "is_opted_out": False,
            "tags": [],
            "created_at": "2026-05-01T00:00:00",
            "updated_at": "2026-05-01T00:00:00",
        }
    ).contacts.get("c1")

    assert contact.source_details == "Synced from Primary Device"


def test_csv_import_errors_are_objects() -> None:
    result = _client(
        {
            "success": True,
            "imported": 1,
            "updated": 0,
            "errors": [{"row": 3, "error": "Invalid phone number"}],
            "rows_processed": 2,
        }
    ).contacts.import_csv({"csv_content": "phone_number\n+6281234567890\nbad"})

    assert result.errors == [{"row": 3, "error": "Invalid phone number"}]


def test_webhook_ping_response_time_is_fractional() -> None:
    result = _client(
        {"success": True, "status_code": 200, "response_time_ms": 123.45}
    ).webhook_subscriptions.ping("w1")

    assert result.response_time_ms == 123.45
