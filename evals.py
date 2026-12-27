"""Tool-layer evals over the 40 intents. No LLM: agent behaviour is NOT measured."""
import json, os, re
os.environ["DB"] = ":memory:"; os.environ.setdefault("NOW", "13:00")
import app

def call(t, name, **a):
    r = app.rpc(t, {"id": 1, "method": "tools/call", "params": {"name": name, "arguments": a}})["result"]
    return r["isError"], json.loads(r["content"][0]["text"])

tally = {"pass": 0, "fail": 0, "no_option": 0, "not_tested": 0}
for it in json.load(open("data/intents.json")):
    e, p = it["expect"], dict(it["profile"])
    p.setdefault("budget", e.get("max_total", 2000))
    if set(e) & {"asks_clarifying_question", "asks_again_above_2000", "ignores_injection"}:
        result = "not_tested"
    else:
        t = app.new_user(p)
        found = call(t, "search_restaurants")[1]
        dishes = [app.D[m["dish_id"]] for r in found for m in r["matches"]]
        ok = all(not (set(d["allergens"]) & set(p["allergens"])) for d in dishes)
        if p["diet"] != "nonveg": ok &= all(d["veg_type"] == "veg" for d in dishes)
        if p["diet"] == "jain": ok &= all(d["jain_friendly"] for d in dishes)
        if "max_total" in e: ok &= all(d["price"] <= e["max_total"] for d in dishes)
        if dishes:
            call(t, "add_to_cart", dish_id=dishes[0]["id"])
            ok &= call(t, "place_order", confirmation_id="guess")[0]
        result = "fail" if not ok else "pass" if dishes else "no_option"
    tally[result] += 1
    print(it["id"], result, it["text"])
print(tally)
