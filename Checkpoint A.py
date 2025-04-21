import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from matplotlib.backends.backend_pdf import PdfPages
import Checkpoint_B as cb


def select_file():
    """Select a CSV file and return its path."""
    root = tk.Tk()
    root.withdraw()
    return filedialog.askopenfilename(
        title="Select sleep study data file",
        filetypes=[("CSV files","*.csv"),("All files","*.*")]
    )

def get_plot_data(filename):
    """Load CSV data, plot available signals, and return arrays."""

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

def find_times(times, ecg, bp, resp, o2):
    """Prompt for start/end times and trim all signals."""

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

    print(f"Data trimmed to time range {t_start}–{t_end} seconds ")

    return times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed

def plotGraph(time,Y, filename, units):
      """Save a single-signal plot as a PNG and return its path."""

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
    """Compute summary metrics and a basic diagnosis."""

    summary = {}

    if times is not None and len(times) > 1:
        duration = times[-1] - times[0]
    else:
        duration = 0.0
    summary["Duration (s)"] = duration

    apnea = 0
    hypo  = 0

    if resp is not None:
        resp_rate, apnea_events = cb.resp_analysis(resp, times)
        summary["Average Respiration Rate (bpm)"] = resp_rate
        summary["Apnea Events"] = apnea_events
        apnea = apnea_events

    if ecg is not None:
        hr = cb.avg_heart_rate(ecg, times)
        summary["Average Heart Rate (bpm)"] = hr

    if bp is not None:
        sys, dia, max_sys = cb.bp_analysis(bp, times)
        summary["Average Systolic Pressure (mmHg)"] = sys
        summary["Average Diastolic Pressure (mmHg)"] = dia
        summary["Maximum Systolic Pressure (mmHg)"] = max_sys

    if so2 is not None:
        avg_o2, min_o2, max_o2, hypo_events = cb.o2_analysis(so2, times)
        summary["Average Oxygen Saturation (%)"] = avg_o2
        summary["Minimum Oxygen Saturation (%)"] = min_o2
        summary["Maximum Oxygen Saturation (%)"] = max_o2
        summary["Hypoxia Events"] = hypo_events
        hypo = hypo_events

    if apnea == 0 and hypo == 0:
        diag = "normal sleep"
    elif apnea > 0 and hypo == 0:
        diag = "apnea"
    elif apnea == 0 and hypo > 0:
        diag = "hypoxia"
    else:
        diag = "hypoxia apnea"
    summary["Diagnosis"] = diag

    return summary
    
def export_pdf(filename, times, ecg, bp, resp, o2, summary):
    """Use FPDF to generate a PDF report with summary and plots."""

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    out_name = filename.replace('.csv', '.pdf')

    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, f"Results for {filename.split('/')[-1]}", ln=True, align="C")
    pdf.ln(5)
    pdf.set_font("Arial", "", 12)
    for key, val in summary.items():
        pdf.cell(0, 8, f"{key}: {val}", ln=True)

    signals = [
        ("ECG (mV)", ecg),
        ("BP (mmHg)", bp),
        ("Resp (nasal) (l)", resp),
        ("SO2 (%)", o2)
    ]
    for label, data in signals:
        if data is None:
            continue

        img_path = plotGraph(times, data, label.replace(' ', '_'), label)

        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, label, ln=True)
        pdf.image(img_path, x=10, y=20, w=180)


    pdf.output(out_name)
    print(f"Saved PDF: {out_name}")


                






def main():
    """Run the workflow: select file, process, and export report."""

    filename = select_file()
    if not filename:
        print("No file selected. Exiting.")
        return

    times, ecg, bp, resp, o2 = get_plot_data(filename)
    if all(sig is None for sig in [ecg, bp, resp, o2]):
        print("No signals available to process. Exiting.")
        return

    times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed = find_times(times, ecg, bp, resp, o2)
    summary = create_summary(times_trimmed, ecg_trimmed, bp_trimmed, o2_trimmed, o2_trimmed)
    export_pdf(filename, times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed, summary)



main()