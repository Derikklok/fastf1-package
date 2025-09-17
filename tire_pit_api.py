from flask import jsonify
import fastf1
import pandas as pd
import os

# Create cache directory if it doesn't exist
cache_dir = "f1_cache"
os.makedirs(cache_dir, exist_ok=True)
# Enable caching
fastf1.Cache.enable_cache("f1_cache")

def get_driver_tire_strategy(year, round_num, driver_code):
    """
    Get tire strategy and pit stop data for a specific driver
    """
    try:
        # Load session
        session = fastf1.get_session(year, round_num, 'R')
        session.load()

        # Get driver laps
        driver_laps = session.laps.pick_driver(driver_code.upper())

        if driver_laps.empty:
            return jsonify({"error": f"No data found for driver {driver_code}"}), 404

        # Get tire strategy data
        tire_strategy = []
        pit_stops = []

        # Process each lap to track tire changes
        current_compound = None
        stint_start_lap = 1

        for idx, lap in driver_laps.iterrows():
            lap_num = int(lap['LapNumber'])
            compound = lap['Compound']
            tire_life = int(lap['TyreLife']) if pd.notna(lap['TyreLife']) else 0
            lap_time = str(lap['LapTime']) if pd.notna(lap['LapTime']) else None

            # Check for tire change (new stint)
            if current_compound != compound:
                # If not the first stint, record the previous stint
                if current_compound is not None:
                    tire_strategy.append({
                        "stint_number": len(tire_strategy) + 1,
                        "compound": current_compound,
                        "start_lap": stint_start_lap,
                        "end_lap": lap_num - 1,
                        "laps_on_compound": lap_num - stint_start_lap
                    })

                    # Record pit stop
                    pit_stops.append({
                        "pit_stop_number": len(pit_stops) + 1,
                        "lap": lap_num,
                        "compound_out": current_compound,
                        "compound_in": compound
                    })

                current_compound = compound
                stint_start_lap = lap_num

        # Add the final stint
        if current_compound is not None:
            final_lap = int(driver_laps['LapNumber'].iloc[-1])
            tire_strategy.append({
                "stint_number": len(tire_strategy) + 1,
                "compound": current_compound,
                "start_lap": stint_start_lap,
                "end_lap": final_lap,
                "laps_on_compound": final_lap - stint_start_lap + 1
            })

        # Get detailed lap-by-lap tire data
        lap_by_lap_tires = []
        for idx, lap in driver_laps.iterrows():
            lap_data = {
                "lap_number": int(lap['LapNumber']),
                "compound": lap['Compound'],
                "tire_life": int(lap['TyreLife']) if pd.notna(lap['TyreLife']) else 0,
                "lap_time": str(lap['LapTime']) if pd.notna(lap['LapTime']) else None,
                "is_fresh_tire": int(lap['TyreLife']) == 1 if pd.notna(lap['TyreLife']) else False
            }
            lap_by_lap_tires.append(lap_data)

        # Get driver info
        driver_info = session.get_driver(driver_code.upper())

        return jsonify({
            "year": year,
            "round": round_num,
            "circuit": session.event['EventName'],
            "driver": {
                "code": driver_code.upper(),
                "full_name": f"{driver_info['FirstName']} {driver_info['LastName']}",
                "team": driver_info['TeamName']
            },
            "tire_strategy": tire_strategy,
            "pit_stops": pit_stops,
            "lap_by_lap_tires": lap_by_lap_tires,
            "total_pit_stops": len(pit_stops)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

def get_all_tire_strategies(year, round_num):
    """
    Get tire strategies for all drivers in a race
    """
    try:
        session = fastf1.get_session(year, round_num, 'R')
        session.load()

        all_strategies = {}

        # Get all drivers
        drivers = session.results['Abbreviation'].unique()

        for driver_code in drivers:
            if pd.isna(driver_code):
                continue

            driver_laps = session.laps.pick_driver(driver_code)

            if driver_laps.empty:
                continue

            # Get tire strategy for this driver
            tire_strategy = []
            current_compound = None
            stint_start_lap = 1

            for idx, lap in driver_laps.iterrows():
                lap_num = int(lap['LapNumber'])
                compound = lap['Compound']

                if current_compound != compound:
                    if current_compound is not None:
                        tire_strategy.append({
                            "compound": current_compound,
                            "start_lap": stint_start_lap,
                            "end_lap": lap_num - 1,
                            "laps": lap_num - stint_start_lap
                        })

                    current_compound = compound
                    stint_start_lap = lap_num

            # Add final stint
            if current_compound is not None:
                final_lap = int(driver_laps['LapNumber'].iloc[-1])
                tire_strategy.append({
                    "compound": current_compound,
                    "start_lap": stint_start_lap,
                    "end_lap": final_lap,
                    "laps": final_lap - stint_start_lap + 1
                })

            # Get driver info
            driver_info = session.get_driver(driver_code)

            all_strategies[driver_code] = {
                "driver_name": f"{driver_info['FirstName']} {driver_info['LastName']}",
                "team": driver_info['TeamName'],
                "strategy": tire_strategy,
                "total_pit_stops": len(tire_strategy) - 1
            }

        return jsonify({
            "year": year,
            "round": round_num,
            "circuit": session.event['EventName'],
            "tire_strategies": all_strategies
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

def get_all_pit_stops(year, round_num):
    """
    Get all pit stops in chronological order
    """
    try:
        session = fastf1.get_session(year, round_num, 'R')
        session.load()

        all_pit_stops = []

        # Get all drivers
        drivers = session.results['Abbreviation'].unique()

        for driver_code in drivers:
            if pd.isna(driver_code):
                continue

            driver_laps = session.laps.pick_driver(driver_code)

            if driver_laps.empty:
                continue

            current_compound = None
            pit_stop_count = 0

            for idx, lap in driver_laps.iterrows():
                lap_num = int(lap['LapNumber'])
                compound = lap['Compound']

                # Detect tire change (pit stop)
                if current_compound is not None and current_compound != compound:
                    pit_stop_count += 1

                    # Get driver info
                    driver_info = session.get_driver(driver_code)

                    all_pit_stops.append({
                        "lap": lap_num,
                        "driver": driver_code,
                        "driver_name": f"{driver_info['FirstName']} {driver_info['LastName']}",
                        "team": driver_info['TeamName'],
                        "pit_stop_number": pit_stop_count,
                        "compound_out": current_compound,
                        "compound_in": compound
                    })

                current_compound = compound

        # Sort by lap number
        all_pit_stops.sort(key=lambda x: x['lap'])

        return jsonify({
            "year": year,
            "round": round_num,
            "circuit": session.event['EventName'],
            "pit_stops": all_pit_stops,
            "total_pit_stops": len(all_pit_stops)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500
