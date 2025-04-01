import json
import matplotlib.pyplot as plt
from data import (time_bp_1, time_bp_2, time_bp_3,
                  pres_bp_1, pres_bp_2, pres_bp_3)

def heart_beats(pressure, time, threshold=60):  
    max_peaks = []
    max_times = []
    min_peaks = []
    min_times = []
    missing_beats = []
    
    for i in range(1, len(pressure) - 1):
        if pressure[i - 1] < pressure[i] > pressure[i + 1] and pressure[i] > threshold:
            max_peaks.append(pressure[i])
            max_times.append(time[i])
    
    for i in range(0,len(max_times) - 1):
        start = time.index(max_times[i])
        end = time.index(max_times[i + 1])
        min_value = min(pressure[start:end])
        min_index = pressure[start:end].index(min_value) + start
        min_peaks.append(min_value)
        min_times.append(time[min_index])
        
        if max_times[i + 1] - max_times[i] > 1.5:
            missing_beats.append((max_times[i], max_times[i + 1]))
    
    return max_peaks, max_times, min_peaks, min_times, missing_beats

def analyze_data(time_data, pressure_data):
    duration = int(time_data[-1]) - int(time_data[0])
    max_pressure = max(pressure_data)
    min_pressure = min(pressure_data)

    max_peaks, max_times, min_peaks, min_times, missing_beats = heart_beats(pressure_data, time_data, 85)
    
    avg_systolic = sum(max_peaks) / len(max_peaks) 
    avg_diastolic = sum(min_peaks) / len(min_peaks) 
    
    if  len(missing_beats) > 0:
        missing_beat ="True" 
    else:
           missing_beat = "False"
    
    result = [
        duration, min_pressure, max_pressure,
        len(min_peaks), avg_systolic, avg_diastolic, missing_beat
    ]
    print(result)  
    
    plt.plot(time_data, pressure_data, 'b-', label='Pressure')
    plt.plot(max_times, max_peaks, 'go', label='Max Peaks')
    plt.plot(min_times, min_peaks, 'ro', label='Min Peaks')
    
    for (start, end) in missing_beats:
        plt.axvspan(start, end,color ='yellow', label='Missing Beat')
    
    plt.xlabel('Time')
    plt.ylabel('Pressure')
    plt.title('Blood Pressure Over Time')
    plt.legend()
    plt.show()
    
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
