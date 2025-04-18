import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks


def get_data(filename):
    '''Loads CSV data and splits into time, ECG, BP, Nasal_resp, SO2 arrays.'''
    load_file = np.loadtxt(filename, delimiter=",", skiprows=1) 
    times, ECG, BP, Nasal_resp, SO2 = np.hsplit(load_file, 5)
    name = filename.replace("data2/", "")
    



    return times, ECG, BP, Nasal_resp, SO2, name



def plot_data(times, ECG, BP, Nasal_resp, SO2, name):
    '''Plots ECG, BP, Nasal_resp, and SO2 data against time on separate subplots.'''

    fig, axs = plt.subplots(4, 1)
    axs[0].plot(times, ECG)
    fig.supxlabel("Time (sec)")
    axs[0].set_ylabel("ECG (mV)")
    axs[1].plot(times, BP)
    axs[1].set_ylabel("BP (mmHg)")
    axs[2].plot(times, Nasal_resp)
    axs[2].set_ylabel("Resp (nasal) (l)")
    axs[3].plot(times, SO2)
    axs[3].set_ylabel("SO2 (%)")
    fig.suptitle(name)
    plt.tight_layout()
    plt.show()
    plt.plot(times, ECG)
    plt.show()
    plt.plot(times, BP)
    plt.show()
    plt.plot(times, Nasal_resp)
 
    times = np.ravel(times)
    Nasal_resp = np.ravel(Nasal_resp)

    # Find peaks
    peaks, _ = find_peaks(Nasal_resp, distance = 400, width = 25, prominence = 0.1)

    # Plot Nasal_resp with peaks
    plt.figure()
    plt.plot(times, Nasal_resp, label='Nasal Respiration')
    plt.plot(times[peaks], Nasal_resp[peaks], 'rx', label='Peaks')
    plt.xlabel('Time (sec)')
    plt.ylabel('Resp (nasal) (l)')
    plt.title('Nasal Respiration with Peaks')
    plt.legend()
    plt.tight_layout()
    plt.show()
    



def avg_heart_rate(ecg_data, time):
    "Helper function for ECG data average heart rate analysis" 
    beats, _ = find_peaks(ecg_data, height=0.4 )
    num_beats= (len(beats)-1)
    first_beat= beats[0]
    time_first_beat= time[first_beat]
    last_beat= beats[-1]
    time_last_beat= time[last_beat]
    rate = (num_beats/(time[last_beat]-time[first_beat]))*60 
    return rate 


def resp_analysis(Resp, time):
    "Helper function for average respiration and apnea diagnosis"
    resp = Resp.flatten()
    apnea_events = 0
    resp_peaks, _ = find_peaks(resp, distance=400, width = 25, prominence = 0.1)
    resp_rate = len(resp_peaks) / ((resp_peaks[-1] - resp_peaks[0]) / 60)
    breath_times = time[resp_peaks]
    for i in range(1, len(resp_peaks)):
        if breath_times[i] - breath_times[i-1] >= 10:
            apnea_events += 1
    return resp_rate, apnea_events

def bp_analysis(bp, time):
    bp_peaks, _ = find_peaks(bp, distance=100)  
    bp_peaks_above_120 = bp_peaks[bp[bp_peaks] > 115] 
    bp_troughs_below_100 = []
    for i in range(1, len(bp_peaks_above_120)):
        start = bp_peaks_above_120[i-1]
        end = bp_peaks_above_120[i]
        segment = bp[start:end]
        min_idx = np.argmin(segment)
        trough_idx = start + min_idx
        if bp[trough_idx] < 100:
            bp_troughs_below_100.append(trough_idx)
    systolic = np.mean(bp[bp_peaks_above_120]) 
    diastolic = np.mean(bp[bp_troughs_below_100]) 
    max_systolic = np.max(bp[bp_peaks_above_120]) 
    return systolic, diastolic, max_systolic 

def o2_analysis(so2, time):
    "analyzes o2 data and returns average, minimum, and maximum oxygen blood level, and if a hypoxia event occured"
    so2 = so2.flatten()
    avg_so2 = np.mean(so2)
    min_so2 = np.min(so2)
    max_so2 = np.max(so2)

    in_event = False
    hypoxia_events = 0


    for i in range(so2.shape[0]):
        if so2[i] < 92:
            if not in_event:
                hypoxia_events += 1
                in_event = True
        else:
            if in_event:
                in_event = False
    return avg_so2, min_so2, max_so2, hypoxia_events


    

def analyze_data(times, ECG, BP, Nasal_resp, SO2):
    '''Analyzes physiological data and calculates various metrics like heart rate, blood pressure,
    respiration rate, apnea events, hypoxia events, and provides a diagnosis based on the analysis

    Parameters:
    times (array): Time points for the data series.
    ECG (array): Electrocardiogram data.
    BP (array): Blood pressure data.
    Nasal_resp (array): Nasal respiration data.
    SO2 (array): Oxygen saturation data.

    Returns:
    dict: A dictionary containing the following metrics:
        - 'Duration (s)': The total duration of the data in seconds.
        - 'Avg HR (bpm)': The average heart rate calculated from the ECG data.
        - 'Avg Systolic (mmHg)': The average systolic blood pressure.
        - 'Avg Diastolic (mmHg)': The average diastolic blood pressure.
        - 'Max Systolic (mmHg)': The maximum systolic blood pressure.
        - 'Avg Resp Rate (bpm)': The average respiration rate.
        - 'Apnea Events': The count of apnea events detected.
        - 'Avg SO2 (%)': The average oxygen saturation.
        - 'Min SO2 (%)': The minimum oxygen saturation.
        - 'Max SO2 (%)': The maximum oxygen saturation.
        - 'Hypoxia Events': The count of hypoxia events detected.
        - 'Diagnosis': A string indicating the sleep diagnosis, based on apnea and hypoxia events.
    
    The function processes the provided data, detects peaks in the ECG, BP, and respiration data,
    and identifies events such as apnea and hypoxia. It then calculates metrics such as heart rate,
    systolic and diastolic blood pressure, respiration rate, and oxygen saturation levels, before
    categorizing the diagnosis into 'normal sleep', 'apnea', 'hypoxia', or 'hypoxia apnea' based on
    the detected events.'''    
    
    
    "find durtation of time data set"
    time = times
    duration = time[-1] - time[0]
    threshold_value = 0.5  

    "detects average heart rate"
    if ECG != None: 
        ecg = ECG.flatten()
        heart_rate= float(avg_heart_rate(ecg,time))
    else:
        heart_rate= "Not recorded" 
    "detects systolic and diastolic pressu"
    if BP!= None: 
        bp = BP.flatten()
        systolic, diastolic, max_systolic = bp_analysis(bp, time)

   
    "detects avg resp rate and apnea event"
    if Nasal_resp!= None:
        resp = Nasal_resp.flatten()
        resp_rate, apnea_events = resp_analysis(resp, time)

     
    "detects if a hypoxia event occurs"
    if SO2 != None: 
        so2 = SO2.flatten()
        avg_so2, min_so2, max_so2, hypoxia_events = o2_analysis(so2, times)



    if apnea_events == 0 and hypoxia_events == 0:
        diagnosis = "normal sleep"
    elif apnea_events > 0 and hypoxia_events == 0:
        diagnosis = "apnea"
    elif apnea_events == 0 and hypoxia_events > 0:
        diagnosis = "hypoxia"
    else:
        diagnosis = "hypoxia apnea"

    y = {
    'Duration (s)': float(duration),
    'Avg HR (bpm)': heart_rate,
    'Avg Systolic (mmHg)': float(systolic),  
    'Avg Diastolic (mmHg)': float(diastolic),  
    'Max Systolic (mmHg)': float(max_systolic), 
    'Avg Resp Rate (bpm)': float(resp_rate),  
    'Apnea Events': apnea_events,
    'Avg SO2 (%)': float(avg_so2), 
    'Min SO2 (%)': float(min_so2),  
    'Max SO2 (%)': float(max_so2),
    'Hypoxia Events': hypoxia_events,
    'Diagnosis': diagnosis
}

    
    print(y)

def main(file):
    "runs entire file using the inputs and outputs of each function"
    x, y, z, a, b, c = get_data(file)
    plot_data(x, y, z, a, b, c)
    analyze_data(x, y, z, a, b)

main("data2/patient_66_1.csv")


