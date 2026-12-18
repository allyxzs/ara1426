import json
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from .core import plan,demo
from .web import PAGE
PORT=14260
def make_handler():
    class H(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def _send(self,code,body,ctype="application/json"):
            b=body if isinstance(body,bytes) else body.encode()
            self.send_response(code);self.send_header("Content-Type",ctype)
            self.send_header("Content-Length",str(len(b)));self.end_headers();self.wfile.write(b)
        def do_GET(self):
            if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
            elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1426","porta":PORT}))
            elif self.path=="/api/demo": self._send(200,json.dumps(demo()))
            else: self._send(404,json.dumps({"error":"not found"}))
        def do_POST(self):
            if self.path!="/api/plan": self._send(404,json.dumps({"error":"not found"}));return
            try:
                n=int(self.headers.get("Content-Length",0));data=json.loads(self.rfile.read(n) or b"{}")
                self._send(200,json.dumps(plan(data)))
            except Exception as e: self._send(400,json.dumps({"error":str(e)}))
    return H
def serve(port=PORT):
    print(f"ARA 1426 at http://127.0.0.1:{port}")
    ThreadingHTTPServer(("127.0.0.1",port),make_handler()).serve_forever()
