import os, sys
from urllib.parse import urlsplit, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
os.environ.setdefault("DATA", os.path.join(ROOT, "data"))
os.environ.setdefault("DB", "/tmp/genie.db")
from app import H

class handler(H):
    def route(self):
        q = parse_qs(urlsplit(self.path).query, keep_blank_values=True)
        if "p" in q:
            self.path = "/" + q["p"][0]

    def do_GET(self):
        self.route()
        super().do_GET()

    def do_POST(self):
        self.route()
        super().do_POST()
