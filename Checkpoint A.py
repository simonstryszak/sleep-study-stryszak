import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from matplotlib.backends.backend_pdf import PdfPages
import Checkpoint_B as cb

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

    
    
    ##Duration of time window
#Average heart rate
#Average systolic pressure
#Average diastolic pressure
#Maximum systolic pressure
#Average respiration rate
#Number of apnea events as determined by a greater than 10 second gap between breaths.
#Average oxygen saturation
#Minimum oxygen saturation
#Maximum oxygen saturation
#Number of hypoxia events as determined by the oxygen saturation decreasing below 92%.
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
    file_chosen= select_file()
    times, ecg, bp, o2,resp = get_plot_data(file_chosen)
    summary = create_summary(times, ecg, bp, o2, resp)
    export_pdf(file_chosen, times, ecg, bp, resp, o2, summary)








    












        
 
    

(select_file("patient_66_1.csv"))

