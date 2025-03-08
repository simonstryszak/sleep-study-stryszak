# READ ME
#edits 
##edits
Title of your Project
Sleep Study 002

Description
What problem are you solving?
The problem is that sleep studies produce so much data that must be analyzed accurately by a healthcare provider. We want to streamline this process in order to improve patient outcomes and diagnose sleep conditions. 

Background
Electrocardiograms (ECG): Measures electrical activity of the heart, detecting abnormalities like arrhythmias.
Blood Pressure (BP): Tracks systolic and diastolic pressure changes to assess cardiovascular function.
Respiration (Breathing Rate & Flow): Identifies irregular breathing patterns and apnea events, which are crucial for diagnosing conditions like sleep apnea.

By analyzing these signals, we can identify patterns and anomalies that indicate potential sleep disorders.


Usage
How to Run Each Team Member’s Program

ECG Analysis (Julia Morgan)
Run python ecg_analysis.py.

The script will analyze time and voltage data to identify heartbeats, heart rate, and potential arrhythmias.
Output will be saved in JSON files (ecg_results_1.json, ecg_results_2.json, etc.).

Blood Pressure Analysis (Mark DeMonte)
Run python bp_analysis.py.
The script will analyze time and blood pressure data to determine systolic/diastolic pressures, max/min heartbeats, detect heartbeats, and flag missing beats.
Output will be saved in JSON files (bp_results_1.json, bp_results_2.json, etc.).

Respiration Analysis (Simon Stryszak)
Run python resp_analysis.py.
The script will analyze time and airflow data to detect breaths, calculate respiration rate, and identify apnea events.

Testing
Our code was cross-checked by our teachers, who verified the outcomes against expected results. We adjusted our code accordingly.


Authors and Acknowledgment
Julia Morgan – ECG Analysis
Mark DeMonte – Blood Pressure Analysis
Simon Stryszak – Respiration Analysis
Special thanks to our instructors and peers for their support in refining our analysis methods.
