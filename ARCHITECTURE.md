# Architecture
client -> /mcp (stateless JSON-RPC) -> tools -> why_not() gate -> SQLite
- Safety is enforced in code at search, menu, cart, preview and place, not by prompt.
- The confirmation id is stored server-side, tied to user and cart+price hash, single use, 5 minutes.
- Limit: the server can't prove a human said yes; that relies on the client's tool approval.
- Descriptions are never returned, to block injected text. Names are truncated but still untrusted.
- Missing diet or allergen data blocks the dish. No delivery fee is assumed.
- Order status is derived from elapsed time (simulated).
