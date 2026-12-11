import os
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = int(os.environ.get("PORT", "8000"))

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
       if self.path == "/chao":
            self.responder(200, "Chao Proyecto Final")
        elif self.path == "/live":
            self.responder(200, "Vivo")
        else:
            self.responder(404, "no encontrado")

    def responder(self, code, texto):
        body = texto.encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


HTTPServer(("0.0.0.0", 8000), HelloWorldHandler).serve_forever()
