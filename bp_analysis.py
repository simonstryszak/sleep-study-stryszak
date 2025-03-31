import json
from data import (time_bp_1, time_bp_2, time_bp_3,
                  pres_bp_1, pres_bp_2, pres_bp_3)
import matlab_

def heart_beats(pressure, time, threshold=60):  
    num_peaks = []
    time_of_beats = []
    
    for i in range(1, len(pressure) - 1):
        if pressure[i - 1] < pressure[i] > pressure[i + 1] and pressure[i] > threshold:
            num_peaks.append(pressure[i])
            time_of_beats.append(time[i])

    num_peaks_count = len(num_peaks)
    p
    
    missing_beat_flag = 0  
    for i in range(1, num_peaks_count):
        missing_beat = time_of_beats[i] - time_of_beats[i - 1]
        if missing_beat > 2.0:  
            missing_beat_flag = 1
    
    return num_peaks_count, missing_beat_flag

def analyze_data(time_data, pressure_data):
    duration = int(time_data[-1]) - int(time_data[0])
    max_pressure = max(pressure_data)
    min_pressure = min(pressure_data)

    num_heart_beats, missing = heart_beats(pressure_data, time_data, 80)

    systolic_pressures = []
    diastolic_pressures = []
    time_of_beats = []

    for i in range(1, len(pressure_data) - 1):
        if pressure_data[i - 1] < pressure_data[i] > pressure_data[i + 1]:  
            time_of_beats.append(time_data[i])

    for i in range(len(time_of_beats) - 1):
        start_idx = time_data.index(time_of_beats[i])
        end_idx = time_data.index(time_of_beats[i + 1])
        systolic_pressures.append(max(pressure_data[start_idx:end_idx]))

    for i in range(len(time_of_beats) - 1):
        start_idx = time_data.index(time_of_beats[i])
        end_idx = time_data.index(time_of_beats[i + 1])
        diastolic_pressures.append(min(pressure_data[start_idx:end_idx]))

    avg_systolic = sum(systolic_pressures) / len(systolic_pressures) 
    avg_diastolic = sum(diastolic_pressures) / len(diastolic_pressures) 
    
    missing_beat = "True" if missing == 1 else "False"

    result = [
        duration, min_pressure, max_pressure,
        num_heart_beats, avg_systolic, avg_diastolic, missing_beat
    ]
    print(result)  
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
