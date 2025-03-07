import json
from data import (time_bp_1, time_bp_2, time_bp_3,
                  pres_bp_1, pres_bp_2, pres_bp_3)

def heart_beats(pressure, time, threshold): 
    num_peaks = []
    time_of_beats = []
    
    for i in range(1, len(pressure) - 1):
        if pressure[i - 1] < pressure[i] > pressure[i + 1] and pressure[i] > threshold:
            num_peaks.append(pressure[i])
            time_of_beats.append(time[i])
    
    num_peaks = len(num_peaks)
    ans = 0  
    
    for i in range(1, num_peaks):
        missing_beat = time_of_beats[i] - time_of_beats[i - 1]
        if missing_beat > 4:  
            ans = 1
    
    return num_peaks, ans

def analyze_data(time_data, pressure_data):
    duration = int(time_data[-1]) - int(time_data[0])
    max_pressure = max(pressure_data)
    min_pressure = min(pressure_data)
    systolic_pressures = []
    diastolic_pressures = []
    last_systolic_time = 0

    num_heart_beats, missing = heart_beats(pressure_data, time_data, 80)
    
    for i in range(1, len(pressure_data)):
        if pressure_data[i - 1] < pressure_data[i]: 
            systolic_pressures.append(pressure_data[i])
            last_systolic_time = time_data[i]
        elif pressure_data[i - 1] > pressure_data[i] and last_systolic_time != 0:
            diastolic_pressures.append(pressure_data[i])
    
    avg_systolic = sum(systolic_pressures) / len(systolic_pressures) if systolic_pressures else 0
    avg_diastolic = sum(diastolic_pressures) / len(diastolic_pressures) if diastolic_pressures else 0
    
    missing_beat = "True" if missing == 1 else "False"
    
    result = [
        duration,
        max_pressure,
        min_pressure,
        num_heart_beats,
        avg_systolic,
        avg_diastolic,
        missing_beat
    ]
    
    return result

def main(time, pressure): 
    one = analyze_data(time, pressure)
    json_object = json.dumps(one)
    return json_object

def function():
    x = main(time_bp_1, pres_bp_1)
    with open("bp_results_1.json", "w") as outfile:
        outfile.write(x)
    y = main(time_bp_2, pres_bp_2)
    with open("bp_results_2.json", "w") as outfile:
        outfile.write(y)
    z = main(time_bp_3, pres_bp_3) 
    with open("bp_results_3.json", "w") as outfile:
        outfile.write(z)

function()
