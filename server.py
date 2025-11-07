import http.server
import socketserver
import json
import urllib.parse

PORT = 8080

class MyHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/api/hello':
            # Serve a simple API response
            response = {'message': 'Hello from Python backend 👋'}
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            # Serve frontend files (HTML, CSS, JS)
            super().do_GET()

    def do_POST(self):
        if self.path == '/api/feedback':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = urllib.parse.parse_qs(post_data.decode())

            name = data.get('name', [''])[0]
            message = data.get('message', [''])[0]

            print(f"Feedback received from {name}: {message}")

            response = {'status': 'success', 'message': f'Thanks {name}, feedback saved!'}
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_error(404, 'Endpoint not found')


if __name__ == "__main__":
    with socketserver.TCPServer(("", PORT), MyHandler) as httpd:
        print(f"🚀 Server running on http://localhost:{PORT}")
        print("Press Ctrl+C to stop.")
        httpd.serve_forever()
