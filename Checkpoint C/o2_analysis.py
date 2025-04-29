import numpy as np
from data import (time_o2sat_1, time_o2sat_2, time_o2sat_3,
                  perc_o2sat_1, perc_o2sat_2, perc_o2sat_3)

def analyze_oxygen_saturation(oxygen_saturation, time_data, window_size_seconds=10):
    time_diffs = np.diff(time_data)
    avg_ox = np.mean(oxygen_saturation)
    min_ox = np.min(oxygen_saturation)
    max_ox = np.max(oxygen_saturation)
    hypoxia_events = 0
    in_event = False
    current_window_time = 0
    window_start_index = 0
    for i in range(1, len(oxygen_saturation)):
        current_window_time += time_diffs[i - 1]  
        
        if current_window_time >= window_size_seconds:
            current_data = oxygen_saturation[window_start_index:i]
            if np.mean(current_data) < 92 and in_event == False:
                hypoxia_events += 1
                in_event = True
            elif np.mean(current_data) >= 92 and in_event == True:
                in_event = False
            
            window_start_index = i
            current_window_time = 0 

    return avg_ox, min_ox, max_ox, hypoxia_events

data_sets = [(time_o2sat_1, perc_o2sat_1), (time_o2sat_2, perc_o2sat_2), (time_o2sat_3, perc_o2sat_3)]
i = 1
for time_data, sat_data in data_sets:
    avg_ox, min_ox, max_ox, hypoxia_events = analyze_oxygen_saturation(np.array(sat_data), np.array(time_data))
    print(f"Results for dataset {i}: {avg_ox}, {min_ox}, {max_ox}, {hypoxia_events}")
    i += 1
