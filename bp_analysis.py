from data import (time_bp_1, time_bp_2, time_bp_3,
                  pres_bp_1, pres_bp_2, pres_bp_3)



def heart_beats(pressure,time,threshold): 
    num_peaks=[]
    time_of_beats = []
    index =0 
    for i in range(0, len(pressure)-1):
        if pressure[i-1]<pressure[i]>pressure[i+1] and pressure[i]> threshold:
            num_peaks.append(pressure[i])
            time_of_beats.append(time[index])
        index+=1
    num_peaks= len(num_peaks)
    for i in range (1,(len(num_peaks))):
                missing_beat = time_of_beats[i] - time_of_beats[i-1]
                if missing_beat > 3 :  
                    missing_beat = True
    return (num_peaks, missing_beat)

def analyze_data(time_data, pressure_data):
    duration = int(time_data[-1]) - int(time_data[0])
    max_pressure = max(pressure_data)
    min_pressure = min(pressure_data)
    systolic_pressures = []
    diastolic_pressures = []
    last_systolic_time = 0

    heart_beats(time_data,pressure_data,90)
    
    for i in range(1, len(pressure_data)):
        if pressure_data[i-1] < pressure_data[i]: 
            systolic_pressures.append(pressure_data[i])
            last_systolic_time = time_data[i]
        elif pressure_data[i-1] > pressure_data[i] and last_systolic_time != 0:
            diastolic_pressures.append(pressure_data[i])
        
        
        missing = heart_beats[1]
        num_heart_beats =  heart_beats[0]


    avg_systolic = sum(systolic_pressures) / len(systolic_pressures) 
    avg_diastolic = sum(diastolic_pressures) / len(diastolic_pressures) 


    result = [
        duration,
        max_pressure,
        min_pressure,
        heart_beats,
        avg_systolic,
        avg_diastolic,
        missing
    ]
    
    return result




print(analyze_data(time_bp_1, pres_bp_1))
