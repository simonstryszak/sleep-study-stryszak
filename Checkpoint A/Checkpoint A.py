import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import find_peaks
from fpdf import FPDF
from matplotlib.backends.backend_pdf import PdfPages
import heart_rate_helper as hr
import bp_helper as bph
import o2helper as o2h
import resp_helper as rsp

def select_file():
    """Select a CSV file and return its path."""
    # Create a hidden Tkinter root window 
    root = tk.Tk()
    root.withdraw()
    # Prompt user to select file; restrict types to CSV and all files
    return filedialog.askopenfilename(
        title="Select sleep study data file",
        filetypes=[("CSV files","*.csv"),("All files","*.*")]
    )


def get_plot_data(filename):
    """Load CSV data, plot available signals, and return arrays."""
    # Load numerical data skipping header row
    load_file = np.loadtxt(filename, delimiter=",", skiprows=1)
    # Read header line to get column names
    with open(filename, 'r') as f:
        headers = f.readline().strip().split(',')

    # Split  array into columns based on number of headers
    splits = np.hsplit(load_file, len(headers))

    times = None
    signals = []
    # Iterate through each column: detect time and signals of interest
    for idx, name in enumerate(headers):
        col = splits[idx].flatten()
        if name == 'time (sec)':
            times = col  # Assign time axis
        elif name in ('ECG (mV)', 'BP (mmHg)', 'SO2 (%)', 'Resp (nasal) (l)'):
            signals.append((col, name))  # Collect signal arrays and labels

    # Handle missing time column
    if times is None:
        print("Error: 'time (sec)' column not found. Cannot plot.")
        return times, None, None, None, None
    # No signals found
    if not signals:
        print("No recognized signals to plot.")
        return times, None, None, None, None

    # Plot each detected signal in its own subplot
    n = len(signals)
    fig, axs = plt.subplots(n, 1, figsize=(8, 2*n))
    if n == 1:
        axs = [axs]  # Ensure axs is iterable
    for ax, (sig, label) in zip(axs, signals):
        ax.plot(times, sig)
        ax.set_xlabel('Time (sec)')
        ax.set_ylabel(label)
        ax.grid(True)

    fig.suptitle(f"Signals from {filename}")
    plt.tight_layout()
    plt.show(block=False)

    # Unpack signals into separate variables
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

    # Ask user for trimming boundaries as raw strings
    t_start_str = input("Enter the start time (in seconds) [leave blank for start]: ")
    t_end_str   = input("Enter the end time   (in seconds) [leave blank for end]: ")

    # If blank, default to true start/end; otherwise convert
    if t_start_str == "":
        t_start = times[0]
    else:
        t_start = float(t_start_str)

    if t_end_str == "":
        t_end = times[-1]
    else:
        t_end = float(t_end_str)

    if t_start < times[0] or t_start is None:
        t_start = times[0]
    if t_end > times[-1] or t_end is None:
        t_end = times[-1]
    if t_start >= t_end:
        print("Invalid time range: start must be less than end.")
        return times, ecg, bp, resp, o2

    # Find indices corresponding to requested times
    start_idx = np.searchsorted(times, t_start, side='left')
    end_idx   = np.searchsorted(times, t_end,   side='right')

    times_trimmed = times[start_idx:end_idx]


    # ECG
    if ecg is not None:
        ecg_trimmed = ecg[start_idx:end_idx]
    else:
        ecg_trimmed = None

    # Blood pressure
    if bp is not None:
        bp_trimmed = bp[start_idx:end_idx]
    else:
        bp_trimmed = None

    # Respiration
    if resp is not None:
        resp_trimmed = resp[start_idx:end_idx]
    else:
        resp_trimmed = None

    # Oxygen saturation
    if o2 is not None:
        o2_trimmed = o2[start_idx:end_idx]
    else:
        o2_trimmed = None

    print(f"Data trimmed to time range {t_start}–{t_end} seconds ")
    return times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed


def plotGraph(time, Y, filename, units):
    """Save a single-signal plot as a PNG and return its path."""

    # Create a figure and plot the signal
    fig = plt.figure()
    plt.plot(time, Y)
    plt.grid(True)
    plt.xlabel("Time (sec)")
    plt.ylabel(units)
    # Export figure to PNG named after the label
    image_path = f"{filename}.png"
    plt.savefig(image_path)
    plt.close(fig)

    return image_path


def create_summary(times, ecg, bp, so2, resp):
    """Compute summary metrics and a basic diagnosis."""

    summary = {}
    # Compute duration of the trimmed interval
    if times is not None and len(times) > 1:
        duration = times[-1] - times[0]
    else:
        duration = 0.0
    summary["Duration (s)"] = duration

    apnea = 0
    hypo  = 0

    # Analyze respiration for rate and apnea events
    if resp is not None:
        resp_rate, apnea_events = rsp.resp_analysis(resp, times)
        summary["Average Respiration Rate (bpm)"] = resp_rate
        summary["Apnea Events"] = apnea_events
        apnea = apnea_events

    # Compute average heart rate from ECG
    if ecg is not None:
        avg_hr = hr.avg_heart_rate(ecg, times)
        summary["Average Heart Rate (bpm)"] = avg_hr

    # Analyze blood pressure for systolic/diastolic averages
    if bp is not None:
        sys, dia, max_sys = bph.bp_analysis(bp, times)
        summary["Average Systolic Pressure (mmHg)"] = sys
        summary["Average Diastolic Pressure (mmHg)"] = dia
        summary["Maximum Systolic Pressure (mmHg)"] = max_sys

    # Analyze oxygen saturation for events
    if so2 is not None:
        avg_o2, min_o2, max_o2, hypo_events = o2h.o2_analysis(so2, times)
        summary["Average Oxygen Saturation (%)"] = avg_o2
        summary["Minimum Oxygen Saturation (%)"] = min_o2
        summary["Maximum Oxygen Saturation (%)"] = max_o2
        summary["Hypoxia Events"] = hypo_events
        hypo = hypo_events

    # Determine a simple diagnosis based on detected events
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
    out_name = out_name[:out_name.rindex("/") - 5] + out_name[out_name.rindex("/")+1:]

    " Create a cover page with file name and the summary of key-values"
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, f"Results for {filename.split('/')[-1]}", ln=True, align="C")
    pdf.ln(5)
    pdf.set_font("Arial", "", 12)
    for key, val in summary.items():
        pdf.cell(0, 8, f"{key}: {val}", ln=True)

    "Iterate over each signal from results dictionary, generate a plot image, and insert into PDF"
    signals = [
        ("ECG (mV)", ecg),
        ("BP (mmHg)", bp),
        ("Resp (nasal) (l)", resp),
        ("SO2 (%)", o2)
    ]
    for label, data in signals:
        if data is None:
            "Skip missing signals, only iterate through signals that are present" 
            continue  
        
        img_path = plotGraph(times, data, label.replace(' ', '_'), label)

        pdf.add_page()
        pdf.set_font("Arial", "B", 14)
        pdf.cell(0, 10, label, ln=True)
        "Embed the saved plot with width scaled to page"
        pdf.image(img_path, x=10, y=20, w=180)
        "Add the relevant calculations under the graph"
        pdf.set_y(160)
        pdf.set_font("Arial", "", 12)
        if data is ecg:
            x= summary.get("Average Heart Rate (bpm)")
            pdf.cell(0, 8, f"Average Heart Rate is {x}", ln=True)
        elif data is bp:
            x= summary.get("Average Systolic Pressure (mmHg)")
            pdf.cell(0, 10, f"Average Systolic Pressure is {x}", ln=True)
            y=summary.get("Average Diastolic Pressure (mmHg)")
            pdf.cell(0, 10, f"Average Diastolic Pressure is {y}", ln=True)
            z=summary.get("Maximum Systolic Pressure (mmHg)")
            pdf.cell(0, 10, f"Max Systolic Pressure is {z}", ln=True)
        elif data is resp:
            x= summary.get("Average Oxygen Saturation (%)")
            pdf.cell(0, 10, f"Average Oxygen Saturation is {x}", ln=True)
            y=summary.get("Minimum Oxygen Saturation (%)")
            pdf.cell(0, 10,f"Min Oxygen Saturationis {y}", ln=True)
            z=summary.get("Maximum Oxygen Saturation (%)")
            pdf.cell(0, 10, f"Max Oxygen Saturation is {z}", ln=True)
        elif data is o2: 
            x= summary.get("Average Respiration Rate (bpm)")
            pdf.cell(0, 10,f"Average Respiration Rate is {x}", ln=True)
            y=summary.get("Apnea Events")
            pdf.cell(0, 10, f"Apnea Events: {y}", ln=True)
            z=summary.get("Hypoxia Events")
            pdf.cell(0,10, f"Hypoxia Events:{z}", ln=True)


    "Write out the PDF file"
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

    # Trim signals to user-defined time window
    times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed = find_times(times, ecg, bp, resp, o2)
    # Compute summary metrics
    summary = create_summary(times_trimmed, ecg_trimmed, bp_trimmed, o2_trimmed, resp_trimmed)
    # Generate PDF report
    export_pdf(filename, times_trimmed, ecg_trimmed, bp_trimmed, resp_trimmed, o2_trimmed, summary)

main()
