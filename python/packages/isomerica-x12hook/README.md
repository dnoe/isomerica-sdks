# `isomerica-x12hook`

Zero-dependency typed Python SDK (Python 3.9+) for [x12hook.dev](https://x12hook.dev) — ANSI X12 EDI parsing, generation, 997/999 acks & GS1-128 labels.

```python
from isomerica_x12hook import X12HookClient, verify_hook_signature

client = X12HookClient(api_key="YOUR_API_KEY")
```
