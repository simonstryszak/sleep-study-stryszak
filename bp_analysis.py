from data import (time_bp_1, time_bp_2, time_bp_3,
                  pres_bp_1, pres_bp_2, pres_bp_3)

def analyze_data(time_data, pressure_data):
    duration = time_data[-1] - time_data[0]
    max_pressure = max(pressure_data)
    min_pressure = min(pressure_data)
    heart_beats = 0
    systolic_pressures = []
    diastolic_pressures = []
    last_systolic_time = None
    missing_beat = False

    for i in range(1, len(pressure_data)):
        if pressure_data[i-1] < pressure_data[i]: 
            systolic_pressures.append(pressure_data[i])
            last_systolic_time = time_data[i]
        elif pressure_data[i-1] > pressure_data[i] and last_systolic_time is not None:
            diastolic_pressures.append(pressure_data[i])
            heart_beats += 1
            if i > 1:
                time_gap = time_data[i] - last_systolic_time
                if time_gap > 2 * (time_data[i] - time_data[i-1]):  
                    missing_beat = True

    avg_systolic = sum(systolic_pressures) / len(systolic_pressures) 
    avg_diastolic = sum(diastolic_pressures) / len(diastolic_pressures) 


    result = [
        duration,
        max_pressure,
        min_pressure,
        heart_beats,
        avg_systolic,
        avg_diastolic,
        missing_beat
    ]
    
    return result


print(analyze_data(time_bp_1,pres_bp_1))