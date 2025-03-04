from data import (time_ecg_1, time_ecg_2, time_ecg_3,
                  volt_ecg_1, volt_ecg_2, volt_ecg_3)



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

   
def missing_beat(t,v,list_of_beats):
    #call the function with beats[1] 
    differences=[list_of_beats[i+1] - list_of_beats[i] for i in range(len(list_of_beats) - 1)]
    avg_difference= (sum(differences)/len(differences))
    for integer in differences: 
        if integer > (avg_difference*1.2):
            missed_beat= True
            return missed_beat 
        else: 
            missed_beat=False 
    return missed_beat


def calculations(t, v):
    duration = (t[-1])- (t[0])
    min_voltage= min(v)
    max_voltage= max(v)
    beats= find_maxs(v,t, 0)
    avg_heart_rate= (int(beats[0]-1)/(beats[1][-1]-beats[1][0]))*60 
    skipped_beat= missing_beat(t,v, beats[1])
    data= [duration, min_voltage, max_voltage, beats[0], avg_heart_rate, skipped_beat]
    print (data)



def main(time, volt): 
    t= time
    v= volt
    calculations(time,volt)


main(time_ecg_1,volt_ecg_1)
main(time_ecg_2, volt_ecg_2)
main(time_ecg_3, volt_ecg_3) 
