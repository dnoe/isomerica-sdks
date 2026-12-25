# `isomerica-edifacthook`

Zero-dependency typed Python SDK (Python 3.9+) for [edifacthook.dev](https://edifacthook.dev) — UN/EDIFACT parsing, DCSA conversion & CONTRL/APERAK acks.

```python
from isomerica_edifacthook import EdifactHookClient, verify_hook_signature

client = EdifactHookClient(api_key="YOUR_API_KEY")
```
