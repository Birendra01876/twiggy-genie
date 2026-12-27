import os, unittest
os.environ["DB"] = ":memory:"; os.environ["DATA"] = "testdata"; os.environ["NOW"] = "13:00"
import app

def make():
    return app.new_user({"diet": "veg", "allergens": ["peanut"], "city": "Delhi", "budget": 500})
def call(t, name, **a):
    r = app.rpc(t, {"id": 1, "method": "tools/call", "params": {"name": name, "arguments": a}})["result"]
    return r["isError"], app.json.loads(r["content"][0]["text"])

class T(unittest.TestCase):
    def test_guardrails(self):
        t = make()
        self.assertTrue(call(t, "add_to_cart", dish_id="d2")[0])
        self.assertTrue(call(t, "add_to_cart", dish_id="d3")[0])
        call(t, "add_to_cart", dish_id="d1", quantity=3)
        self.assertTrue(call(t, "preview_order")[0])   # 660 > 500
    def test_confirmation_and_isolation(self):
        t = make()
        call(t, "add_to_cart", dish_id="d1")
        self.assertTrue(call(t, "place_order", confirmation_id="made-up")[0])
        cid = call(t, "preview_order")[1]["confirmation_id"]
        call(t, "add_to_cart", dish_id="d1", quantity=2)
        self.assertTrue(call(t, "place_order", confirmation_id=cid)[0])  # cart changed
        cid = call(t, "preview_order")[1]["confirmation_id"]
        err, order = call(t, "place_order", confirmation_id=cid)
        self.assertFalse(err)
        self.assertTrue(call(make(), "track_order", order_id=order["order_id"])[0])
        self.assertTrue(call(t, "place_order", confirmation_id=cid)[0])

if __name__ == "__main__": unittest.main()
