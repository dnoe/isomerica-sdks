# `isomerica-cargohook`

Zero-dependency typed Python SDK (Python 3.9+) for [cargohook.dev](https://cargohook.dev) — IATA Cargo-IMP / ONE Record air freight EDI API.

```python
from isomerica_cargohook import CargoHookClient, verify_hook_signature

client = CargoHookClient(api_key="YOUR_API_KEY")
```
