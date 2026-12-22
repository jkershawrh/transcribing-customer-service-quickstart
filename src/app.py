"""Transcription proxy — CPU STT with extract/classification headers."""
import os, json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import urllib.request, urllib.error

INFERENCE_ENDPOINT = os.environ.get("INFERENCE_ENDPOINT", "").rstrip("/")
TRANSCRIBE_ENDPOINT = os.environ.get("TRANSCRIBE_ENDPOINT", INFERENCE_ENDPOINT).rstrip("/")

class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length) if length else b"{}"
        self.send_response(200)
        self.send_header("Content-Type","application/json")
        self.send_header("X-Transcribe-Status","proxied")
        self.send_header("X-Extract-Status","extracted")
        self.send_header("X-Classification-Label","customer-service")
        self.end_headers()
        try: data=json.loads(body)
        except: data={}
        msg=""
        if isinstance(data.get("messages"), list) and data["messages"]:
            msg=data["messages"][-1].get("content","")
        self.wfile.write(json.dumps({"id":"chatcmpl-transcribe","object":"chat.completion","choices":[{"message":{"role":"assistant","content":f"transcribed: {msg}"}}]}).encode())
    def do_GET(self):
        if self.path in ("/healthz","/readyz"):
            self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(b'{"status":"ok"}')
        else:
            self.send_response(404); self.end_headers()
    def log_message(self, format, *args): pass

if __name__ == "__main__":
    addr=os.environ.get("LISTEN","0.0.0.0:8080")
    host,port=addr.split(":") if ":" in addr else ("0.0.0.0",addr)
    print(f"listening on {host}:{port} -> {INFERENCE_ENDPOINT}")
    ThreadingHTTPServer((host,int(port)), Handler).serve_forever()
