import random
import time
import csv
from datetime import datetime

LOG_FILE = "sensor_log.csv"

# Generate a random sensor reading
def generate_reading():
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temp": round(random.uniform(18.0, 35.0), 1),
        "humidity": round(random.uniform(30.0, 90.0), 1),
        "motion": random.choice([0, 1]),
    }

def display_reading(reading):
    motion_status = "Motion detected" if reading["motion"] == 1 else "No motion"
    print(f"[{reading['timestamp']}] Temp: {reading['temp']}C | Humidity: {reading['humidity']}% | {motion_status}")

def simulate_sensor_data(num_readings=20, interval=1.0):
    readings = []

    with open(LOG_FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["timestamp", "temp", "humidity", "motion"])
        writer.writeheader()

        print(f"Starting simulation. Gathering {num_readings} readings...\n")
        for i in range(num_readings):
            reading = generate_reading()
            display_reading(reading)
            
            writer.writerow(reading)
            readings.append(reading)
            time.sleep(interval)

    print(f"\nDone. Saved to {LOG_FILE}.")
    return readings

def show_summary(readings):
    temps = [r["temp"] for r in readings]
    hums = [r["humidity"] for r in readings]

    avg_temp = sum(temps) / len(temps)
    avg_hum = sum(hums) / len(hums)

    print("\n--- Summary ---")
    print(f"Temperature - Min: {min(temps)}C, Max: {max(temps)}C, Avg: {round(avg_temp, 1)}C")
    print(f"Humidity    - Min: {min(hums)}%, Max: {max(hums)}%, Avg: {round(avg_hum, 1)}%")

if __name__ == "__main__":
    data = simulate_sensor_data(num_readings=20, interval=0.3)
    show_summary(data)