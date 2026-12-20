"""Local test server (not for exposing to other computers). Requires Python 3."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path

class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

if __name__ == "__main__":
    root = str(Path(__file__).resolve().parent)
    print("Preview: http://localhost:5173/")
    print("Manifest: http://localhost:5173/manifest.json")
    with ThreadingHTTPServer(("127.0.0.1", 5173), partial(Handler, directory=root)) as server:
        try: server.serve_forever()
        except KeyboardInterrupt: pass
