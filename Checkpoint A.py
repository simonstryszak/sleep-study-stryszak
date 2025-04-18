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

def create_summary(): 
    if times!= None: 
        
      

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








    












        
 
    

get_plot_data(select_file())

