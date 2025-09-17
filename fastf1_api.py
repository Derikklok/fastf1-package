# fastf1_api.py
import os
from flask import Flask, jsonify
import fastf1

app = Flask(__name__)

# Create cache directory if it doesn't exist
cache_dir = "f1_cache"
os.makedirs(cache_dir, exist_ok=True)
# Enable caching (optional but recommended to avoid re-downloading data each call)
fastf1.Cache.enable_cache("f1_cache")

@app.route("/season/<int:year>/round/<int:round_num>", methods=["GET"])
def get_race_data(year, round_num):
    try:
        # Load session (race session by default)
        session = fastf1.get_session(year, round_num, 'R')
        session.load()

        # Extract race results
        results = []
        for driver in session.results.itertuples():
            results.append({
                "driver": driver.Abbreviation,
                "position": int(driver.Position),
                "team": driver.TeamName,
                "time": str(driver.Time),
                "status": driver.Status
            })

        return jsonify({
            "year": year,
            "round": round_num,
            "circuit": session.event['EventName'],
            "results": results
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route("/season/<int:year>/round/<int:round_num>/laps", methods=["GET"])
def get_lap_data(year, round_num):
    try:
        session = fastf1.get_session(year, round_num, 'R')
        session.load()

        laps = session.laps
        lap_data = laps[["Driver", "LapNumber", "LapTime"]].head(20).to_dict(orient="records")

        return jsonify(lap_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5002)
