import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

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
