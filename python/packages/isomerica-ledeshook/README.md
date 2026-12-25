# `isomerica-ledeshook`

Zero-dependency typed Python SDK (Python 3.9+) for [ledeshook.dev](https://ledeshook.dev) — LEDES 1998B/2000/XML legal e-billing validation & conversion.

```python
from isomerica_ledeshook import LedesHookClient, verify_hook_signature

client = LedesHookClient(api_key="YOUR_API_KEY")
```
