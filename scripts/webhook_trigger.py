import http.server
import socketserver
import subprocess
from datetime import datetime

PORT = 9000

class ServerlessTriggerHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Jaise hi is URL par koi hit aayega (Event trigger)
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] 🔔 WEBHOOK EVENT RECEIVED: Market Close Signal Triggered!")
        
        # Yeh command tere Serverless function ko jaga kar execute karegi
        subprocess.run("python3 scripts/eod_summary.py", shell=True)
        
        # Browser ko confirmation bhejna
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Market Close Webhook Processed! Serverless Function Executed Successfully.")

# Ek chota sa listener jo background mein wait karega
with socketserver.TCPServer(("", PORT), ServerlessTriggerHandler) as httpd:
    print(f"🌐 Webhook Listener active on port {PORT}...")
    print("Waiting for the Market Close Event trigger...")
    httpd.serve_forever()
