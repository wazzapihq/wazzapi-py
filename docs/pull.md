# Pull events

Use Pull when the consumer cannot expose a public HTTPS webhook. The SDK long-polls the same event types webhooks deliver.

Management uses the org API key. Polling uses the dedicated Pull token returned on create/rotate (`wzpull_...`).

## Create a subscription

```python
from wazzapi import WazzapiClient

with WazzapiClient(api_key="your-api-key") as client:
    created = client.pull_subscriptions.create(
        ["message.received", "device.connection_failed"],
        description="private CRM consumer",
    )
    token = created.token  # visible once — store it securely
```

## Consume events

`PullSubscriptionConsumer` persists `next_offset` only after `on_event` succeeds for the whole batch. Use a durable store; an in-memory integer is lost on restart.

See `examples/pull_events.py`.

```python
from wazzapi import PullSubscriptionConsumer

consumer = PullSubscriptionConsumer(
    client=client,
    subscription_id=created.id,
    token=token,
    offset_store=store,
    on_event=lambda event: print(event.sequence, event.event_id, event.event_type),
    timeout=50,
)
consumer.run()
```

The client uses a transport timeout of server `timeout` + 10 seconds. One active poller per subscription; a second poller raises `WazzapiPollerConflictError`. An offset older than retained data raises `WazzapiCursorExpiredError`.
