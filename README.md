# FastF1 API - Formula 1 Data Service

A comprehensive REST API for accessing Formula 1 race data, tire strategies, and pit stop information using the FastF1 library.

## Features

- 🏎️ **Race Results**: Get complete race results with driver positions, times, and status
- 📊 **Lap Data**: Access detailed lap-by-lap timing information
- 🛞 **Tire Strategies**: Analyze individual driver tire strategies and pit stops
- 🔄 **Pit Stop Analysis**: Track all pit stops and tire changes across races
- 📈 **Comparative Analysis**: Compare strategies between all drivers in a race

## Installation

### Prerequisites

- Python 3.7+
- pip package manager

### Setup

1. **Clone or download the project**
   ```bash
   cd fastf1-api
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source .venv/bin/activate
     ```

4. **Install required packages**
   ```bash
   pip install flask fastf1 pandas
   ```

## Usage

### Starting the API

Run the main application:
```bash
python app.py
```

The API will be available at: `http://localhost:5002`

### API Documentation

Visit the root endpoint for API documentation:
```
GET http://localhost:5002/
```

## API Endpoints

### 1. Race Results
Get complete race results for a specific race.

**Endpoint:** `GET /season/{year}/round/{round_num}`

**Example:**
```
GET /season/2023/round/1
```

**Response:**
```json
{
  "year": 2023,
  "round": 1,
  "circuit": "Bahrain Grand Prix",
  "results": [
    {
      "driver": "VER",
      "position": 1,
      "team": "Red Bull Racing Honda RBPT",
      "time": "0:01:33:56.736000",
      "status": "Finished"
    }
  ]
}
```

### 2. Lap Data
Get lap-by-lap timing data for a race.

**Endpoint:** `GET /season/{year}/round/{round_num}/laps`

**Example:**
```
GET /season/2023/round/1/laps
```

### 3. Driver Tire Strategy
Get detailed tire strategy and pit stop data for a specific driver.

**Endpoint:** `GET /season/{year}/round/{round_num}/driver/{driver_code}/tire-strategy`

**Example:**
```
GET /season/2023/round/1/driver/VER/tire-strategy
```

**Response:**
```json
{
  "year": 2023,
  "round": 1,
  "circuit": "Bahrain Grand Prix",
  "driver": {
    "code": "VER",
    "full_name": "Max Verstappen",
    "team": "Red Bull Racing Honda RBPT"
  },
  "tire_strategy": [
    {
      "stint_number": 1,
      "compound": "MEDIUM",
      "start_lap": 1,
      "end_lap": 18,
      "laps_on_compound": 18
    }
  ],
  "pit_stops": [
    {
      "pit_stop_number": 1,
      "lap": 19,
      "compound_out": "MEDIUM",
      "compound_in": "HARD"
    }
  ],
  "lap_by_lap_tires": [
    {
      "lap_number": 1,
      "compound": "MEDIUM",
      "tire_life": 1,
      "lap_time": "0:01:32.652000",
      "is_fresh_tire": true
    }
  ],
  "total_pit_stops": 1
}
```

### 4. All Tire Strategies
Compare tire strategies for all drivers in a race.

**Endpoint:** `GET /season/{year}/round/{round_num}/tire-strategies`

**Example:**
```
GET /season/2023/round/1/tire-strategies
```

### 5. All Pit Stops
Get all pit stops in chronological order for a race.

**Endpoint:** `GET /season/{year}/round/{round_num}/pit-stops`

**Example:**
```
GET /season/2023/round/1/pit-stops
```

**Response:**
```json
{
  "year": 2023,
  "round": 1,
  "circuit": "Bahrain Grand Prix",
  "pit_stops": [
    {
      "lap": 15,
      "driver": "ALB",
      "driver_name": "Alexander Albon",
      "team": "Williams Mercedes",
      "pit_stop_number": 1,
      "compound_out": "MEDIUM",
      "compound_in": "HARD"
    }
  ],
  "total_pit_stops": 25
}
```

## Driver Codes

Common F1 driver codes (2023 season):
- **VER** - Max Verstappen
- **PER** - Sergio Pérez
- **HAM** - Lewis Hamilton
- **RUS** - George Russell
- **LEC** - Charles Leclerc
- **SAI** - Carlos Sainz
- **NOR** - Lando Norris
- **PIA** - Oscar Piastri
- **ALO** - Fernando Alonso
- **STR** - Lance Stroll

## Race Calendar

### 2023 Season Round Numbers:
1. Bahrain Grand Prix
2. Saudi Arabian Grand Prix
3. Australian Grand Prix
4. Azerbaijan Grand Prix
5. Miami Grand Prix
6. Monaco Grand Prix
7. Spanish Grand Prix
8. Canadian Grand Prix
9. Austrian Grand Prix
10. British Grand Prix
11. Hungarian Grand Prix
12. Belgian Grand Prix
13. Dutch Grand Prix
14. Italian Grand Prix
15. Singapore Grand Prix
16. Japanese Grand Prix
17. Qatar Grand Prix
18. United States Grand Prix
19. Mexico City Grand Prix
20. São Paulo Grand Prix
21. Las Vegas Grand Prix
22. Abu Dhabi Grand Prix

## Tire Compounds

F1 uses different tire compounds:
- **SOFT** - Fastest, least durable (Red sidewall)
- **MEDIUM** - Balanced performance (Yellow sidewall)
- **HARD** - Slowest, most durable (White sidewall)
- **INTERMEDIATE** - For wet conditions (Green sidewall)
- **WET** - For very wet conditions (Blue sidewall)

## Data Caching

The API automatically caches F1 data to improve performance:
- Cache directory: `f1_cache/`
- Data is stored locally to avoid re-downloading
- First request for new data may take longer
- Subsequent requests are much faster

## Project Structure

```
fastf1-api/
├── app.py              # Main Flask application
├── fastf1_api.py       # Basic race data endpoints
├── tire_pit_api.py     # Tire strategy and pit stop endpoints
├── f1_cache/           # Cached F1 data (auto-generated)
└── README.md           # This file
```

## Technical Details

### Built With
- **Flask** - Web framework
- **FastF1** - F1 data library
- **Pandas** - Data manipulation

### Key Features
- RESTful API design
- JSON responses
- Error handling
- Data validation
- Automatic caching
- Comprehensive tire analysis
- Pit stop tracking

## Error Handling

The API includes comprehensive error handling:
- Invalid driver codes return 404
- Data parsing errors return 500 with error details
- Missing race data returns appropriate error messages

## Use Cases

- **Strategy Analysis**: Compare different tire strategies between drivers
- **Pit Stop Research**: Analyze pit stop timing and effectiveness
- **Race Analysis**: Study lap-by-lap performance data
- **Team Comparison**: Compare strategies between different teams
- **Historical Analysis**: Access data from multiple seasons

## Contributing

Feel free to contribute by:
- Adding new endpoints
- Improving error handling
- Adding data validation
- Enhancing documentation

## Notes

- Some historical data may not be available for older seasons
- Data accuracy depends on the FastF1 library
- Internet connection required for initial data download
- Cached data persists between sessions

## Support

For issues with:
- **API functionality**: Check error messages in responses
- **Data availability**: Verify year/round combinations
- **Driver codes**: Use official F1 three-letter codes
- **Performance**: Ensure data is cached after first request
