import time
import os
from sensor_simulator import generate_reading

history = []

while True:
    # get a new reading
    reading = generate_reading()
    history.append(reading)
    
    # keep only the last 10 readings
    if len(history) > 10:
        history.pop(0)
        
    # clear the screen
    os.system("cls")
    
    print("--- IOT DASHBOARD ---")
    print("Current Temp:", reading["temp"], "C")
    print("Current Humidity:", reading["humidity"], "%")
    print("---------------------\n")
    
    # print headers using tabs
    print("Time \t\t\t Temp \t Humidity \t Motion")
    print("-------------------------------------------------------")
    
    # loop through our history and print rows
    for row in history:
        # simple if statement for motion
        if row["motion"] == 1:
            motion = "Yes"
        else:
            motion = "No"
            
        # print using commas and tabs
        print(row["timestamp"], "\t", row["temp"], "\t", row["humidity"], "\t\t", motion)
        
    # wait 2 seconds before looping again
    time.sleep(2)