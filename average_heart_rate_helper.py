import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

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
