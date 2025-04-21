import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from matplotlib.backends.backend_pdf import PdfPages
import Checkpoint_B as cb


def select_file():
    """Open a file dialog without showing the root window, then destroy it cleanly."""
    root = tk.Tk()
    root.withdraw()             
    root.attributes('-topmost', True) 
       

    filename = filedialog.askopenfilename(
        parent=root,
        title="Select sleep study data file",
        filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
    )

    root.destroy()             
    return filename


def get_plot_data(filename):

    load_file = np.loadtxt(filename, delimiter=",", skiprows=1)
    with open(filename, 'r') as f:
        headers = f.readline().strip().split(',')

    splits = np.hsplit(load_file, len(headers))

    times = None
    signals = []
    for idx, name in enumerate(headers):
        col = splits[idx].flatten()
        if name == 'time (sec)':
            times = col
        elif name in ('ECG (mV)', 'BP (mmHg)', 'SO2 (%)', 'Resp (nasal) (l)'):
            signals.append((col, name))

    if times is None:
        print("Error: 'time (sec)' column not found. Cannot plot.")
        return times, None, None, None, None
    if not signals:
        print("No recognized signals to plot.")
        return times, None, None, None, None

    n = len(signals)
    fig, axs = plt.subplots(n, 1, figsize=(8, 2*n))
    if n == 1:
        axs = [axs]
    for ax, (sig, label) in zip(axs, signals):
        ax.plot(times, sig)
        ax.set_xlabel('Time (sec)')
        ax.set_ylabel(label)
        ax.grid(True)

    fig.suptitle(f"Signals from {filename}")
    plt.tight_layout()
    plt.show(block = False)
    ecg = bp = resp = o2 = None
    for sig, label in signals:
        if label == 'ECG (mV)':
            ecg = sig
        elif label == 'BP (mmHg)':
            bp = sig
        elif label == 'SO2 (%)':
            o2 = sig
        elif label == 'Resp (nasal) (l)':
            resp = sig

    return times, ecg, bp, resp, o2

##def get_plot_data(filename):
    load_file = np.loadtxt(filename, delimiter=",", skiprows=1)
    with open(filename, 'r') as f:
        header = f.readline().strip().split(',')
    np.hsplit(load_file, len(header))
    print(header)
    times = ecg = bp = o2 = resp = None
    times = None
    signals = []
    for i, name in enumerate(headers):
        col = data[:, i]
        if name == 'time (sec)':
            times = col
        elif name == 'ECG (mV)':
            signals.append((col, name))
        elif name == 'BP (mmHg)':
            signals.append((col, name))
        elif name == 'SO2 (%)':
            signals.append((col, name))
        elif name == 'Resp (nasal) (l)':
            signals.append((col, name))
    signals = []
    if ecg is not None:
        signals.append((ecg, "ECG (mV)"))
    if bp is not None:
        signals.append((bp, "BP (mmHg)"))
    if resp is not None:
        signals.append((resp, "Resp (nasal) (l)"))
    if o2 is not None:
        signals.append((o2, "SO2 (%)"))

    # Ensure we have time and at least one signal
    if times is None or not signals:
        print("Required columns not found. Cannot plot.")
        return

    # Create one subplot per signal
    fig, axs = plt.subplots(len(signals), 1, figsize=(8, 2*len(signals)), squeeze=False)
    for idx, (series, label) in enumerate(signals):
        axs[idx, 0].plot(times, series)
        axs[idx, 0].set_ylabel(label)
    fig.suptitle(f"Signals from {filename}")
    axs[-1, 0].set_xlabel('Time (sec)')
    plt.tight_layout()
    plt.show()

    return times, ecg, bp, resp, o2

    



  

  

   

    print(f"Data trimmed to indices {start} through {stop}, total {len(times)} points.")
    return times, ecg, bp, resp, o2

def find_times(times, ecg, bp, resp, o2):
    t_start = float(input("Enter the start time (in seconds): "))
    t_end = float(input("Enter the end time (in seconds): "))
    if t_start < times[0] or t_start == None:
        t_start = times[0]
    if t_end > times[-1] or t_end == None:
        t_end = times[-1]
    if t_start >= t_end:
        print("Invalid time range: start must be less than end.")
        return times, ecg, bp, resp, o2

    start_idx = np.searchsorted(times, t_start, side='left')
    end_idx = np.searchsorted(times, t_end, side='right')

    times_trimmed = times[start_idx:end_idx]
    ecg_trimmed  = ecg[start_idx:end_idx]  if ecg is not None else None
    bp_trimmed   = bp[start_idx:end_idx]   if bp  is not None else None
    resp_trimmed = resp[start_idx:end_idx] if resp is not None else None
    o2_trimmed   = o2[start_idx:end_idx]   if o2  is not None else None

    print(f"Data trimmed to time range {t_start}–{t_end} seconds "
          f"(indices {start_idx}:{end_idx})")
    return times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed

def plotGraph(time,Y, filename, units):
      fig = plt.figure()
      plt.plot(time,Y)
      plt.grid()
      plt.xlabel("Time (sec)")
      plt.ylabel(units)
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
            data_resp = cb.resp_analysis(resp, times)
            summary["Average Respiration Rate"] = data_resp[0]
            summary["Apnea Events"] = data_resp[1]

        if ecg is not None:
            data_heartrate = cb.avg_heart_rate(ecg, times)
            summary["Average Heart Rate"] = data_heartrate

        if bp is not None:
            data_bp = cb.bp_analysis(bp, times)
            summary["Average Systolic Pressure"] = data_bp[0]
            summary["Average Diastolic Pressure"] = data_bp[1]
            summary["Max Systolic Pressure"] = data_bp[2]

        if so2 is not None:
            data_so2 = cb.o2_analysis(so2, times)
            summary["Average Oxygen Saturation"] = data_so2[0]
            summary["Min Oxygen Saturation"] = data_so2[1]
            summary["Max Oxygen Saturation"] = data_so2[2]
            summary["Hypoxia Events"] = data_so2[3]

        if so2 and resp is not None:
            data_so2 = cb.o2_analysis(so2, times)
            hypoxia_events = data_so2[3]
            data_resp = cb.resp_analysis(resp, times)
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


    
      

def export_pdf(filename, times, ecg, bp, resp, o2, summary):
    pdf=FPDF()
    pdf_name= filename.replace(".csv", ".pdf")
    pdf.add_page()
    pdf.set_font("Arial", "B", 24)
    pdf.cell(0, 10, text = f"Results for {filename}", ln=True, align="C")
    analysis = cb.analyze_data(times, ecg, bp, resp, o2)
    pdf.cell(0,10, text= "Summary Section")
    for name, results in summary.items():
        if name== "Duration": 
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name== "Average Heart Rate":
           pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name=="Average Respiration Rate":
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name == "Average Systolic Pressure":
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name == "Average Diastolic Pressure":
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name== "Average Respiration Rate":
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name== "Average Oxygen Saturation":
            pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        if name== "Min Oxygen Saturation":
           pdf.cell(0, 10, text= f"{name} is {results}", ln=True)
        

    data = ecg, bp, resp, o2
    signals = {"ECG Signal Data": [ecg, "ECG (mV)"], "BP Signal Data": [bp, "BP (mmHg)"],"Respiration Signal Data": [resp,"Resp (nasal)"],"Oxygen Signal Data":[o2, "SO2 (%)"]}
    
    for label, data in signals.items():
        if data is not None:
            pdf.ln(10)
            pdf.set_font("Arial", "B", 12)
            pdf.cell(0, 10, text=label, ln=True)
            img_path = plotGraph(times,data[0], label.replace(" ","_"), data[1])
            pdf.image(img_path, w=180)
            if data== ecg:
                x= summary.get("Average Heart Rate")
                pdf.cell(0, 10, text= f"Average Heart Rate is {x}", ln=True)
            if data== bp:
                x= summary.get("Average Systolic Pressure")
                pdf.cell(0, 10, text= f"Average Systolic Pressure is {x}", ln=True)
                y=summary.get("Average Diastolic Pressure")
                pdf.cell(0, 10, text= f"Average Diastolic Pressure is {y}", ln=True)
                z=summary.get("Max Systolic Pressure")
                pdf.cell(0, 10, text= f"Max Systolic Pressure is {z}", ln=True)
            if data== resp:
                x= summary.get("Average Respiration Rate")
                pdf.cell(0, 10, text= f"Average Respiration Rate is {x}", ln=True)
                y=summary.get("Apnea Events")
                pdf.cell(0, 10, text= f"Apnea Events {y}", ln=True)
            if data== o2: 
                x= summary.get("Average Oxygen Saturation")
                pdf.cell(0, 10, text= f"Average Oxygen Saturation is {x}", ln=True)
                y=summary.get("Min Oxygen Saturation")
                pdf.cell(0, 10, text= f"Min Oxygen Saturationis {y}", ln=True)
                z=summary.get("Max Oxygen Saturation")
                pdf.cell(0, 10, text= f"Max Oxygen Saturation is {z}", ln=True)
               
    pdf.output(pdf_name)

def main():
    file = select_file()
    if not file:
        print("No file selected, exiting.")
        return

    times, ecg, bp, resp, o2 = get_plot_data(file)

    find_times(times, ecg, bp, resp, o2)

main()