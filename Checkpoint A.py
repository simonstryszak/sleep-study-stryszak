import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from Checkpoint_B import analyze_data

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


def export_pdf(filename, times, ecg, bp, resp, o2):
    pdf=FPDF
    pdf_name= filename.replace(".csv", ".pdf")
    pdf.add_page
    pdf.set_font("Arial", "B", 24)
    pdf.cell(0, 10, txt = f"Results for {filename}", ln=True, align="C")

    analysis = analyze_data(times, ecg, bp, resp, o2)
    for key, value in analysis.items():
        pdf.cell(200, 10, txt=f"{key}: {value}", ln=True)












        
 
    

get_plot_data(select_file())

