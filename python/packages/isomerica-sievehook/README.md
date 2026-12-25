# `isomerica-sievehook`

Zero-dependency typed Python SDK (Python 3.9+) for [sievehook.dev](https://sievehook.dev) — Inbound webhook signature verification, dedup & filtering.

```python
from isomerica_sievehook import SieveHookClient, verify_hook_signature

client = SieveHookClient(api_key="YOUR_API_KEY")
```
