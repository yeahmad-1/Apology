import http.server
import socketserver
import socket
import os

# Function to find a free port automatically
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('', 0))
        return s.getsockname()[1]

def start_server():
    port = find_free_port()
    Handler = http.server.SimpleHTTPRequestHandler
    
    # Ensure we are in the directory of this script
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    with socketserver.TCPServer(("", port), Handler) as httpd:
        print("========================================")
        print(" 💖 Shahid's Apology Site is LIVE! 💖")
        print("========================================")
        print(f"\n🌐 Local URL: http://localhost:{port}")
        print("\n----------------------------------------")
        print("HOW TO SHARE ONLINE:")
        print("1. Keep this window OPEN.")
        print("2. Open a NEW terminal/cmd and type:")
        print(f"   ssh -R 80:localhost:{port} serve.rs")
        print("3. Send the public link to her!")
        print("----------------------------------------")
        print("\n(Press Ctrl+C to stop the server)")
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n🛑 Server stopped.")

if __name__ == "__main__":
    start_server()
