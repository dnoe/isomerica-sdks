# `isomerica-epcishook`

Zero-dependency typed Python SDK (Python 3.9+) for [epcishook.dev](https://epcishook.dev) — GS1 EPCIS 2.0/1.2 XML & JSON-LD supply-chain event webhooks.

```python
from isomerica_epcishook import EpcisHookClient, verify_hook_signature

client = EpcisHookClient(api_key="YOUR_API_KEY")
```
