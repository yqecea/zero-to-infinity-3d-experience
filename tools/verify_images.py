import http.server
import socketserver
import threading
import urllib.request
import os
import sys
import re
import time

PORT = 8123  # Using a less common port
HTML_FILE = 'index.html'

def start_server():
    # Suppress server logs
    class QuietHandler(http.server.SimpleHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

    try:
        with socketserver.TCPServer(("", PORT), QuietHandler) as httpd:
            httpd.serve_forever()
    except OSError as e:
        print(f"Could not start server: {e}")

def verify():
    # Start server in background thread
    server_thread = threading.Thread(target=start_server, daemon=True)
    server_thread.start()

    # Wait for server to start
    time.sleep(1)

    with open(HTML_FILE, 'r') as f:
        content = f.read()

    # Find all src attributes pointing to .webp
    matches = re.findall(r'src=["\'](assets/images/[^"\']+\.webp)["\']', content)

    print(f"Found {len(matches)} WebP image references in HTML.")

    failed = 0
    checked = set()

    for path in matches:
        if path in checked:
            continue
        checked.add(path)

        url = f"http://localhost:{PORT}/{path}"
        try:
            with urllib.request.urlopen(url) as response:
                code = response.getcode()
                if code == 200:
                    print(f"OK: {path}")
                else:
                    print(f"FAIL: {path} (Status {code})")
                    failed += 1
        except Exception as e:
            print(f"FAIL: {path} ({e})")
            failed += 1

    if failed == 0 and len(matches) > 0:
        print("\nSUCCESS: All referenced WebP images are accessible.")
    elif len(matches) == 0:
        print("\nWARNING: No WebP images found in HTML.")
    else:
        print(f"\nFAILURE: {failed} images failed to load.")
        sys.exit(1)

if __name__ == '__main__':
    verify()
