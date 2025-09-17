# app.py - Main Flask application
import os
from flask import Flask, jsonify
import fastf1

# Import route functions from other modules
from fastf1_api import get_race_data, get_lap_data
from tire_pit_api import get_driver_tire_strategy, get_all_tire_strategies, get_all_pit_stops

app = Flask(__name__)

# Create cache directory if it doesn't exist
cache_dir = "f1_cache"
os.makedirs(cache_dir, exist_ok=True)
# Enable caching
fastf1.Cache.enable_cache("f1_cache")

# Register routes from fastf1_api.py
app.add_url_rule("/season/<int:year>/round/<int:round_num>", "get_race_data", get_race_data, methods=["GET"])
app.add_url_rule("/season/<int:year>/round/<int:round_num>/laps", "get_lap_data", get_lap_data, methods=["GET"])

# Register routes from tire_pit_api.py
app.add_url_rule("/season/<int:year>/round/<int:round_num>/driver/<driver_code>/tire-strategy", "get_driver_tire_strategy", get_driver_tire_strategy, methods=["GET"])
app.add_url_rule("/season/<int:year>/round/<int:round_num>/tire-strategies", "get_all_tire_strategies", get_all_tire_strategies, methods=["GET"])
app.add_url_rule("/season/<int:year>/round/<int:round_num>/pit-stops", "get_all_pit_stops", get_all_pit_stops, methods=["GET"])

@app.route("/", methods=["GET"])
def home():
    """API documentation endpoint"""
    return jsonify({
        "message": "FastF1 API - Formula 1 Data Service",
        "endpoints": {
            "race_results": "/season/{year}/round/{round_num}",
            "lap_data": "/season/{year}/round/{round_num}/laps",
            "driver_tire_strategy": "/season/{year}/round/{round_num}/driver/{driver_code}/tire-strategy",
            "all_tire_strategies": "/season/{year}/round/{round_num}/tire-strategies",
            "all_pit_stops": "/season/{year}/round/{round_num}/pit-stops"
        },
        "example_usage": {
            "race_results": "/season/2023/round/1",
            "driver_tire_strategy": "/season/2023/round/1/driver/VER/tire-strategy",
            "all_tire_strategies": "/season/2023/round/1/tire-strategies",
            "pit_stops": "/season/2023/round/1/pit-stops"
        }
    })

if __name__ == "__main__":
    app.run(debug=True, port=5002)

