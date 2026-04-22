# data_simulator.py
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import random
from config import PLANTS, THRESHOLDS

def get_sensor_value(param, spike=False):
    t = THRESHOLDS[param]
    if spike:
        # Generate a value above threshold
        return round(t["max"] * random.uniform(1.05, 1.3), 2)
    else:
        # Normal range with slight noise
        return round(random.uniform(t["min"] * 0.95, t["max"] * 0.95), 2)

def get_plant_snapshot(plant_id):
    """Returns current parameter readings for one plant."""
    spike_chance = 0.12  # 12% chance of a spike per parameter
    data = {}
    for param in THRESHOLDS:
        spike = random.random() < spike_chance
        data[param] = get_sensor_value(param, spike)
    data["plant_id"] = plant_id
    data["timestamp"] = datetime.now()
    return data

def get_all_plants_snapshot():
    """Returns DataFrame with latest readings for all plants."""
    rows = [get_plant_snapshot(pid) for pid in PLANTS]
    return pd.DataFrame(rows).set_index("plant_id")

def get_time_series(plant_id, param, points=60):
    """Generates historical time-series for a parameter."""
    now = datetime.now()
    times = [now - timedelta(seconds=5 * i) for i in range(points)][::-1]
    values = []
    for _ in range(points):
        spike = random.random() < 0.08
        values.append(get_sensor_value(param, spike))
    return pd.DataFrame({"timestamp": times, "value": values})

def get_alert_history(n=50):
    """Generates fake historical alert records."""
    rows = []
    for _ in range(n):
        param = random.choice(list(THRESHOLDS.keys()))
        plant = random.choice(list(PLANTS.keys()))
        t = THRESHOLDS[param]
        val = round(t["max"] * random.uniform(1.05, 1.4), 2)
        severity = "CRITICAL" if val > t["critical"] else "WARNING"
        rows.append({
            "timestamp": datetime.now() - timedelta(minutes=random.randint(1, 1440)),
            "plant": plant,
            "parameter": param,
            "value": val,
            "threshold": t["max"],
            "unit": t["unit"],
            "severity": severity,
            "status": random.choice(["Active", "Active", "Resolved"]),
        })
    return pd.DataFrame(rows).sort_values("timestamp", ascending=False)

def get_defect_log(n=100):
    defect_types = ["Surface Crack", "Dimensional Variance", "Thermal Deformation",
                    "Weld Defect", "Pressure Leak", "Vibration Fatigue", "Electrical Fault"]
    rows = []
    for _ in range(n):
        rows.append({
            "id": f"DEF-{random.randint(1000,9999)}",
            "timestamp": datetime.now() - timedelta(minutes=random.randint(1, 2880)),
            "plant": random.choice(list(PLANTS.keys())),
            "robot": f"R{random.randint(1,5):02d}",
            "defect_type": random.choice(defect_types),
            "severity": random.choice(["Low", "Medium", "High", "Critical"]),
            "confidence": round(random.uniform(0.72, 0.99), 2),
            "status": random.choice(["Open", "Open", "Under Review", "Resolved"]),
        })
    return pd.DataFrame(rows).sort_values("timestamp", ascending=False)