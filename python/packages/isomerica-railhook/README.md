# `isomerica-railhook`

Zero-dependency typed Python SDK (Python 3.9+) for [railhook.dev](https://railhook.dev) — Rail EDI 404/417/CLM, AEI tag decode & EVN validation webhooks.

```python
from isomerica_railhook import RailHookClient, verify_hook_signature

client = RailHookClient(api_key="YOUR_API_KEY")
```
