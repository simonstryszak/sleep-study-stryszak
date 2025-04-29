import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks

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

