import http.server
import socketserver
import os

PORT = 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Disable aggressive caching for development
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

class ThreadedTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == '__main__':
    for port in (3000, 3001, 3002, 3003, 8080):
        try:
            with ThreadedTCPServer(("", port), Handler) as httpd:
                print(f"Serving Velpula Ramu Website at http://localhost:{port}", flush=True)
                httpd.serve_forever()
            break
        except OSError:
            continue
    else:
        raise RuntimeError("Could not bind to any port in (3000, 3001, 3002, 3003, 8080)")
