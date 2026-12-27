# Twiggy Genie (backend + MCP)
Python 3.10+, no dependencies. `python app.py`, test with `python -m unittest`.

Token: `curl -X POST $URL/api/eval/token -d '{"diet":"veg","allergens":["peanut"],"city":"Delhi","budget":500}'`
MCP: `$URL/mcp` with `Authorization: Bearer <token>`.

`data/` is the provided dataset; `python evals.py` runs the tool-layer evals. ETA is assumed to be prep time + 15 min.
Not built: Genie web chat (G1-G3), agent-level evals, full REST API, bonus.

## Live demo
https://twiggy-genie-two-gamma-32.vercel.app (MCP endpoint: /mcp)

## Known limitations
- Storage is temporary on Vercel (/tmp), so tokens, carts and orders can be lost.
- No Genie web chat or full REST API yet.
