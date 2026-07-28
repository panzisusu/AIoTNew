import http.server
import socketserver
import urllib.parse
import sqlite3
import json
import os

PORT = 8000
DB_PATH = os.path.join(os.path.dirname(__file__), "aiotdb.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sensors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        humidity DECIMAL(4,1) DEFAULT 0,
        temperature DECIMAL(4,1) DEFAULT 0,
        time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    cursor.execute("SELECT COUNT(*) FROM sensors")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("INSERT INTO sensors (humidity, temperature) VALUES (?, ?)", [
            (85.0, 34.0),
            (82.5, 32.8),
            (78.1, 30.5)
        ])
    conn.commit()
    conn.close()

init_db()

class RequestHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        query = urllib.parse.parse_qs(parsed_url.query)

        if path in ["/getData.php", "/api.php"]:
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, humidity, temperature, time FROM sensors ORDER BY id DESC LIMIT 20")
            rows = cursor.fetchall()
            conn.close()
            data = [{"id": r[0], "humidity": r[1], "temperature": r[2], "time": str(r[3])} for r in reversed(rows)]
            self.wfile.write(json.dumps(data).encode("utf-8"))
            return

        if path == "/addData.php":
            temp = query.get("temperature", [None])[0]
            hum = query.get("humidity", [None])[0]
            if temp is not None and hum is not None:
                conn = sqlite3.connect(DB_PATH)
                cursor = conn.cursor()
                cursor.execute("INSERT INTO sensors (humidity, temperature) VALUES (?, ?)", (hum, temp))
                conn.commit()
                last_id = cursor.lastrowid
                conn.close()
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "success", "id": last_id}).encode("utf-8"))
            else:
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "message": "Missing temperature or humidity"}).encode("utf-8"))
            return

        if path == "/" or path == "":
            self.path = "/index.html"

        return http.server.SimpleHTTPRequestHandler.do_GET(self)

if __name__ == "__main__":
    os.chdir(os.path.dirname(__file__))
    with socketserver.TCPServer(("127.0.0.1", PORT), RequestHandler) as httpd:
        print(f"Server running at http://127.0.0.1:{PORT}")
        httpd.serve_forever()
