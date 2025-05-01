import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
def resp_analysis(Resp, time):
    "Helper function for average respiration and apnea diagnosis"
    resp = Resp.flatten()
    apnea_events = 0
    resp_peaks, _ = find_peaks(resp, distance=300, width = 25, prominence = 0.1)
    resp_rate = len(resp_peaks) / ((resp_peaks[-1] - resp_peaks[0]) / 60)
    breath_times = time[resp_peaks]
    for i in range(1, len(resp_peaks)):
        if breath_times[i] - breath_times[i-1] >= 10:
            apnea_events += 1
    return resp_rate, apnea_events

