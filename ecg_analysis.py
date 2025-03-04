from data import (time_ecg_1, time_ecg_2, time_ecg_3,
                  volt_ecg_1, volt_ecg_2, volt_ecg_3)


def main(time, volt): 
    t= time
    v= volt

def find_maxs(v,t,threshold): 
    peaks=[]
    time_beats = []
    index =0 
    for i in range(0, len(v)-1):
        if v[i-1]<v[i]>v[i+1] and v[i]> threshold:
            peaks.append(v[i])
            time_beats.append(t[index])
        index+=1
    num_peaks= len(peaks)

    

    return (num_peaks, time_beats)

    

def calculations(t, v):
    duration = (t[-1])- (t[0])
    min_voltage= min(v)
    max_voltage= max(v)
    beats= find_maxs(v,t, 0)
    avg_heart_rate= (int(beats[0]-1)/(beats[1][-1]-beats[1][0]))*60 
    print(duration, min_voltage, max_voltage, beats[0], avg_heart_rate)


def main(time,volt):
    calculations(time,volt)
    

   





main(time_ecg_1,volt_ecg_1)
