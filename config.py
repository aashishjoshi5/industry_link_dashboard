# config.py

PLANTS = {
    "Plant_A": {"location": "Mumbai", "robots": 4, "lines": 6},
    "Plant_B": {"location": "Chennai", "robots": 3, "lines": 4},
    "Plant_C": {"location": "Pune",   "robots": 5, "lines": 8},
    "Plant_D": {"location": "Delhi",  "robots": 2, "lines": 3},
}

# Parameter thresholds — (min_normal, max_normal, unit)
THRESHOLDS = {
    "temperature":  {"min": 20,  "max": 85,   "unit": "°C",  "critical": 100},
    "pressure":     {"min": 1.0, "max": 6.0,  "unit": "bar", "critical": 7.5},
    "current":      {"min": 0,   "max": 15,   "unit": "A",   "critical": 18},
    "vibration":    {"min": 0,   "max": 5.0,  "unit": "mm/s","critical": 8.0},
    "humidity":     {"min": 30,  "max": 70,   "unit": "%",   "critical": 85},
    "voltage":      {"min": 210, "max": 240,  "unit": "V",   "critical": 250},
    "rpm":          {"min": 800, "max": 3000, "unit": "RPM", "critical": 3500},
}

REFRESH_INTERVAL = 3  # seconds