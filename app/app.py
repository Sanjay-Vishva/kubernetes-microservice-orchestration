from flask import Flask, request, jsonify
from flask_cors import CORS
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)
CORS(app)  # <-- this line

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route("/ingest", methods=["POST"])
def ingest_data():
    data = request.json
    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO air_quality_data (city, country, aqi, pm25, pm10, no2, so2, co, o3)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
    """
    values = (
        data["city"],
        data["country"],
        data["aqi"],
        data.get("pm25"),
        data.get("pm10"),
        data.get("no2"),
        data.get("so2"),
        data.get("co"),
        data.get("o3")
    )

    cursor.execute(query, values)
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Data ingested successfully"}, 201

@app.route("/air-quality", methods=["GET"])
def get_air_quality():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT city, country, aqi, pm25, pm10, recorded_at
    FROM air_quality_data
    ORDER BY recorded_at DESC
    LIMIT 20
    """
    cursor.execute(query)
    rows = cursor.fetchall()

    cursor.close()
    conn.close()

    return jsonify(rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
