# Webhooks

WazzAPI sends webhook events to your endpoint for incoming messages, message status updates, and device status changes.

## Verify and parse

Always verify the signature before parsing the payload:

```python
from wazzapi import WebhookHandler

handler = WebhookHandler("your-webhook-secret")
webhook = handler.verify_and_parse(raw_body, request.headers)

print(webhook.event_type)
print(webhook.data.model_dump())
```

## Headers

WazzAPI sends these headers with every webhook:

| Header | Description |
|--------|-------------|
| `X-Wazzapi-Signature` | HMAC-SHA256 signature of the raw body |
| `X-Wazzapi-Event` | Event type (e.g., `message.received`) |
| `X-Wazzapi-Event-ID` | Unique event ID |

## Supported events

### Message events

- `message.received` — incoming message
- `message.sent` — outbound message accepted by WhatsApp
- `message.delivered` — outbound message delivered
- `message.read` — outbound message read by recipient
- `message.failed` — outbound message failed
- `message.reaction` — contact added, changed, or removed an emoji reaction

### Device events

- `device.connected` — WhatsApp device connected
- `device.disconnected` — WhatsApp device disconnected
- `device.connection_failed` — WhatsApp device failed to connect

Payloads include additive `schema_version` and a stable canonical `event_id`. `id` remains the delivery identifier.

## Working with message webhooks

Message events include Inbox-parity fields: `content`, `conversation_id`, media fields, and a nested `message` object (same shape as realtime inbox `message.created`).

```python
from wazzapi import WebhookHandler
from wazzapi.models import PublicMessageWebhook

handler = WebhookHandler("your-webhook-secret")
webhook = handler.verify_and_parse(raw_body, request.headers)

if isinstance(webhook, PublicMessageWebhook):
    print(webhook.data.phone_number)
    print(webhook.data.content)
    print(webhook.data.conversation_id)
    print(webhook.data.message)  # full Inbox-shaped dict when present
    print(webhook.data.status)
    print(webhook.data.message_type)
```

## Working with reaction webhooks

```python
from wazzapi import WebhookHandler
from wazzapi.models import PublicReactionWebhook

handler = WebhookHandler("your-webhook-secret")
webhook = handler.verify_and_parse(raw_body, request.headers)

if isinstance(webhook, PublicReactionWebhook):
    print(webhook.data.sender)
    print(webhook.data.emoji)
    print(webhook.data.action)  # "added" or "removed"
    print(webhook.data.target_whatsapp_message_id)
```

## Working with device webhooks

```python
from wazzapi import WebhookHandler
from wazzapi.models import PublicDeviceWebhook

handler = WebhookHandler("your-webhook-secret")
webhook = handler.verify_and_parse(raw_body, request.headers)

if isinstance(webhook, PublicDeviceWebhook):
    print(webhook.data.status)
    print(webhook.data.reason)
```

## Parse only (without verification)

For debugging or if you handle verification separately:

```python
from wazzapi import WebhookHandler

handler = WebhookHandler("your-webhook-secret")
webhook = handler.parse(raw_body)
print(webhook.event_type)
```

## Low-level signature verification

```python
from wazzapi import generate_webhook_signature, verify_webhook_signature

expected = generate_webhook_signature(raw_body, "your-webhook-secret")
is_valid = verify_webhook_signature(raw_body, request.headers["X-Wazzapi-Signature"], "your-webhook-secret")
```
