# `isomerica-spoolhook`

Zero-dependency typed Python SDK (Python 3.9+) for [spoolhook.dev](https://spoolhook.dev) — Zero-custody durable webhook queue, FIFO ordering & DLQ replay.

```python
from isomerica_spoolhook import SpoolHookClient, verify_hook_signature

client = SpoolHookClient(api_key="YOUR_API_KEY")
```
