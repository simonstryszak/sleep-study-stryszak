import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from matplotlib.backends.backend_pdf import PdfPages
from Checkpoint_B import *

def select_file():
    root = tk.Tk()
    root.withdraw()
    file_path = filedialog.askopenfilename(title = "Select sleep study data file")
    return file_path

def get_plot_data(filename):
    load_file = np.loadtxt(filename, delimiter=",", skiprows=1) 
    with open(filename, 'r') as f:
        header = f.readline().strip().split(',')
    np.hsplit(load_file, len(header))
    print(header)
    times = ecg = bp = o2 = resp = None
    for i, name in enumerate(header):
        if name == 'time (sec)':
            times = load_file[:, i]
        if name == 'ECG (mV)':
            ecg = load_file[:, i]
        if name == 'BP (mmHg)':
            bp = load_file[:, i]
        if name == 'SO2 (%)':
            o2 = load_file[:, i]
        if name == 'Resp (nasal) (l)':
            resp = load_file[:, i]

    signals = []
    if ecg is not None:
        signals.append((ecg, "ECG (mV)"))
    if bp is not None:
        signals.append((bp, "BP (mmHg)"))
    if resp is not None:
        signals.append((resp, "Resp (nasal) (l)"))
    if o2 is not None:
        signals.append((o2, "SO2 (%)"))
    
    fig, axs = plt.subplots(len(header), 1)
    print(times)

    for i, (data, ylabel) in enumerate(signals):
        axs[i].plot(times, data)
        axs[i].set_ylabel(ylabel)
    fig.suptitle(name)
    plt.tight_layout()
    plt.show()


    

    return times, ecg, bp, resp, o2


def find_times(times, ecg, bp, resp, o2):
    start = int(input("Please enter the start of the desired timeframe:"))
    stop = int(input("Please enter the end of the desired timeframe:"))
    if start is None:
        start = 0
    if stop is None:
        stop = len(times)
    times = times[start:stop]
    ecg = ecg[start:stop]
    bp = bp[start:stop]
    resp = resp[start:stop]
    o2 = o2[start:stop]
    return times, ecg, bp, resp, o2

    

def plotGraph(time,Y, filename):
      fig = plt.figure()
      plt.plot(time,Y)
      plt.grid()
      image_path = f"{filename}.png"
      plt.savefig(image_path)
      plt.close(fig)
      return image_path


    
def create_summary(times, ecg, bp, so2, resp): 
        summary = {}   
        if times is not None:
         duration = times[-1] - times[0]
        summary["Duration (s)"] = duration

        if resp is not None:
            data_resp = resp_analysis(resp, times)
            summary["Average Respiration Rate"] = data_resp[0]
            summary["Apnea Events"] = data_resp[1]

        if ecg is not None:
            data_heartrate = avg_heart_rate(ecg, times)
            summary["Average Heart Rate"] = data_heartrate

        if bp is not None:
            data_bp = bp_analysis(bp, times)
            summary["Average Systolic Pressure"] = data_bp[0]
            summary["Average Diastolic Pressure"] = data_bp[1]
            summary["Max Systolic Pressure"] = data_bp[2]

        if so2 is not None:
            data_so2 = o2_analysis(so2, times)
            summary["Average Oxygen Saturation"] = data_so2[0]
            summary["Min Oxygen Saturation"] = data_so2[1]
            summary["Max Oxygen Saturation"] = data_so2[2]
            summary["Hypoxia Events"] = data_so2[3]

        if so2 and resp is not None:
            data_so2 = o2_analysis(so2, times)
            hypoxia_events = data_so2[3]
            data_resp = resp_analysis(resp, times)
            apnea_events = data_resp[1]
            if apnea_events == 0 and hypoxia_events == 0:
                diagnosis = "normal sleep"
            elif apnea_events > 0 and hypoxia_events == 0:
                diagnosis = "apnea"
            elif apnea_events == 0 and hypoxia_events > 0:
                diagnosis = "hypoxia"
            else:
                diagnosis = "hypoxia apnea"
            
        summary["Diagnosis"] = diagnosis

        return summary


        


  
        


def export_pdf(filename, times, ecg, bp, resp, o2):
    pdf=FPDF()
    pdf_name= filename.replace(".csv", ".pdf")
    pdf.add_page()
    pdf.set_font("Arial", "B", 24)
    pdf.cell(0, 10, text = f"Results for {filename}", ln=True, align="C")
    analysis = analyze_data(times, ecg, bp, resp, o2)
    pdf.cell(0,10, text= "Summary Section")
    for key, value in analysis:
        if value!= None:
            pdf.cell(0, 10, text=f"{key}: {value}", ln=True)
    data = ecg, bp, resp, o2
    signals = {"ECG Signal Data": ecg, "BP Signal Data": bp, "Respiration Signal Data": resp, "Oxygen Signal Data": o2}
    for label, data in signals.items():
        if data is not None:
            pdf.ln(10)
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, text=label, ln=True)
            img_path = plotGraph(times, data, label.replace(" ", "_"))
            pdf.image(img_path, w=180)
    pdf.output(pdf_name)








    












        
 
    

(select_file("patient_66_1.csv"))

