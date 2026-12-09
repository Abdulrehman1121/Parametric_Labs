import os
import sys
import json
import mimetypes
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

PORT = 8000
HOST = "127.0.0.1"

# Ensure common web MIME types are recognized
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("text/css", ".css")
mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("application/json", ".json")

class ParametricRequestHandler(SimpleHTTPRequestHandler):
    def translate_path(self, path):
        # Resolve clean paths without trailing slashes
        parsed = urlparse(path)
        clean_path = parsed.path
        
        # Check if requesting /services, /work, etc. without trailing slash
        local_dir = clean_path.strip("/")
        if local_dir and os.path.isdir(local_dir):
            index_in_dir = os.path.join(local_dir, "index.html")
            if os.path.exists(index_in_dir):
                return os.path.abspath(index_in_dir)
                
        return super().translate_path(path)

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path.rstrip("/") == "/api/contact":
            content_length = int(self.headers.get("Content-Length", 0))
            post_data = self.rfile.read(content_length)
            
            print(f"\n[PARAMETRIC LABS API] Received Quote Request ({content_length} bytes)")
            
            # Respond with 200 OK JSON
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            
            response = {
                "status": "success",
                "message": "Quote request received! Abdullah and our engineering team will review your specifications and respond within 24 hours."
            }
            self.wfile.write(json.dumps(response).encode("utf-8"))
        else:
            self.send_error(404, "Endpoint not found")

    def end_headers(self):
        # Prevent aggressive browser caching during local development
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

def run_server():
    server_address = (HOST, PORT)
    httpd = HTTPServer(server_address, ParametricRequestHandler)
    print("=" * 60)
    print(f"  PARAMETRIC LABS Local Server Running")
    print(f"  Local URL:    http://localhost:{PORT}/")
    print(f"  Network URL:  http://127.0.0.1:{PORT}/")
    print("=" * 60)
    print(f"  Available Pages:")
    print(f"   • Home:      http://localhost:{PORT}/")
    print(f"   • Services:  http://localhost:{PORT}/services/")
    print(f"   • Work:      http://localhost:{PORT}/work/")
    print(f"   • Process:   http://localhost:{PORT}/process/")
    print(f"   • About:     http://localhost:{PORT}/about/")
    print(f"   • Contact:   http://localhost:{PORT}/contact/")
    print(f"   • 404:       http://localhost:{PORT}/404.html")
    print("=" * 60)
    sys.stdout.flush()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == "__main__":
    run_server()

