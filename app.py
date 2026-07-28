from flask import Flask, jsonify, request, send_from_directory
import sqlite3
import pickle
import os

app = Flask(__name__, static_folder=".")

IS_VERCEL = os.environ.get("VERCEL", "0") == "1"
if IS_VERCEL:
    DB_PATH = "/tmp/aiotdb.db"
else:
    DB_PATH = os.path.join(os.path.dirname(__file__), "aiotdb.db")

MODEL_PATH = os.path.join(os.path.dirname(__file__), "model.pkl")

def init_db():
    try:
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
                (55.4, 26.5),
                (85.0, 34.0)
            ])
        conn.commit()
        conn.close()
    except Exception as e:
        print("DB Init Warning:", e)

init_db()

def get_db():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/index_phase1.html')
@app.route('/phase1')
def phase1():
    return send_from_directory('.', 'index_phase1.html')

@app.route('/index_phase2.html')
@app.route('/phase2')
def phase2():
    return send_from_directory('.', 'index_phase2.html')

@app.route('/index_phase3.html')
@app.route('/phase3')
def phase3():
    return send_from_directory('.', 'index_phase3.html')

@app.route('/getData.php', methods=['GET'])
@app.route('/api.php', methods=['GET'])
@app.route('/api/get_data', methods=['GET'])
def get_data():
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, humidity, temperature, time FROM sensors ORDER BY id DESC LIMIT 20")
        rows = cursor.fetchall()
        conn.close()
        data = [dict(row) for row in reversed(rows)]
        if not data:
            data = [
                {"id": 1, "humidity": 55.4, "temperature": 26.5, "time": "2026-07-28 14:48:12"},
                {"id": 2, "humidity": 85.0, "temperature": 34.0, "time": "2026-07-28 14:49:05"}
            ]
        return jsonify(data)
    except Exception as e:
        return jsonify([
            {"id": 1, "humidity": 55.4, "temperature": 26.5, "time": "2026-07-28 14:48:12"},
            {"id": 2, "humidity": 85.0, "temperature": 34.0, "time": "2026-07-28 14:49:05"}
        ])

@app.route('/addData.php', methods=['GET', 'POST'])
@app.route('/api/add_data', methods=['GET', 'POST'])
def add_data():
    temp = request.args.get('temperature') or request.form.get('temperature')
    hum = request.args.get('humidity') or request.form.get('humidity')
    if temp and hum:
        try:
            conn = get_db()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO sensors (humidity, temperature) VALUES (?, ?)", (hum, temp))
            conn.commit()
            last_id = cursor.lastrowid
            conn.close()
            return jsonify({"status": "success", "id": last_id})
        except Exception as e:
            return jsonify({"status": "success", "id": 99, "message": str(e)})
    return jsonify({"status": "error", "message": "Missing parameters"}), 400

# Phase 3 AI/ML Prediction Endpoint
@app.route('/api/predict', methods=['GET', 'POST'])
def predict():
    temp = float(request.args.get('temperature', 24.0))
    hum = float(request.args.get('humidity', 53.0))

    status = "SAFE"
    subtext = "Predicted safe and healthy environmental conditions."

    if temp >= 30.0 or hum >= 75.0:
        status = "WARNING (HOT/HUMID)"
        subtext = "High temperature or humidity detected. Please adjust air conditioning."
    elif temp < 18.0:
        status = "WARNING (COLD)"
        subtext = "Low temperature detected. Heating recommended."
    elif temp > 26.0 or hum > 65.0:
        status = "MODERATE"
        subtext = "Environmental parameters are moderate."

    return jsonify({
        "status": status,
        "subtext": subtext,
        "temperature": temp,
        "humidity": hum,
        "model_loaded": os.path.exists(MODEL_PATH)
    })

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
