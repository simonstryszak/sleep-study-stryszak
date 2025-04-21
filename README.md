

Sleep Study 002

# Description
The problem is that sleep studies produce so much data that must be analyzed accurately by a healthcare provider. We want to streamline this process in order to improve patient outcomes and diagnose sleep conditions. 

# Background
Electrocardiograms (ECG): Measures electrical activity of the heart, detecting abnormalities like arrhythmias.
Blood Pressure (BP): Tracks systolic and diastolic pressure changes to assess cardiovascular function.
Respiration (Breathing Rate & Flow): Identifies irregular breathing patterns and apnea events, which are crucial for diagnosing conditions like sleep apnea.

By analyzing these signals, we can identify patterns and anomalies that indicate potential sleep disorders.

 Electrocadiagrams (ECGs) are used to monitor heart health during sleep based on the electrical activity of the heart. Each time the heart beats, it has an electrical impulse that is recorded by sensors attached to the chest. Blood pressure is measured using a blood pressure cuff. Blood pressure is the force that the blood pushes against the arteries of the walls with as the blood pumps. Also, respiration rates are monitored to detect irregular breathing patterns that could be linked with conditions like sleep apnea. 

# Usage

Julia Morgan- ECG Analysis: 
The program is run by importing the data sets into the main function in pairs corresponding to each ECG trial. The function expects the parameters of time stamps and voltage recorded by the ECG, these inputs should be stored in lists. The output to expect is a json file that includes all of the calculations (minimum voltage, maximum voltage, number of beats, etc) in a dictionary with labels for each output value. 

Simon
My function operates by importing 2 data sets: flow and time. Both pieces of data are stored in lists. Using this data, my function outputs the maximum and minimum flow rate, the duration of the test, the number of breaths taken in the time span, and the average breath flow. It stores these value in 3 respective json files, each corresponding to the 3 tests run. 


Mark DeMonte - Blood Pressure Analysis

The program is run by importing the datasets of blood pressure readings and their corresponding time stamps into the main function. These inputs should be stored in lists. The function processes the data to identify maximum and minimum pressure values, the duration of the test, the number of diastolic pressure points, and the average systolic and diastolic pressures. It also detects missing beats if there are significant time gaps between peaks. The output is a JSON file that includes all of these calculations into three lists, each corresponding to the 3 test runs.

# Checkpoint B 

The function in checkpoint B takes the data in the form of a csv file and imports, plots, and anyalyzes the data
in order to accurately produce sleep disorder diagnoses. All of these functions occur when you put the file name into the main function, and the data within is converted to numpy arrays correlating to the four data types produced in a sleep study (times, ECGs, BP, O2, and respiration rates). The diagnoses and data is returned in a dictionary based on values collected from interpreting peaks and distance between peaks in the grapphs of ECG, BP, 02, and respiration rates versus time. If no appnea or hypoxia events were detected during the sleep study, the function returns "normal sleep", otherwise the appropriate diagnoses is returend. 

# Testing


Julia Morgan
To test my code, I compared the numerical outputs to the provided jpeg graphs of each data set. For example, to test data set one I compared the results from the file ecg_results_1.json to ecg_data_1.jpeg. I was able to confirm that the minimum and maxiumum values of voltage were correct by locating them on the graph. I counted the number of peaks over 0.2 in order to ensure that I had the correct number of heart beats. Visually, I was able to tell that there was not a skipped beat. I had to calculate the average beats per minute to compare to the data found by the format. 

Simon 
My function determines the number of breaths by finding local minima and maxima using trends in the flow list to calculate when the value is increasing or decreasing. This code can be used to find relevant pieces of data within a respiration analysis. This is a useful tool in developing a diagnosis for sleep apnea, one of the outputs of my function. Using a calculation with respective inputs calculated through my function, a generalized diagnosis for sleep apnea can be made

Mark DeMonte
To validate my code, I plotted the blood pressure data alongside the identified systolic and diastolic peaks with matlab to ensure they aligned with expected values. I compared my calculated minimum and maximum pressures to the plotted data and confirmed that they were correct. Additionally, I plotted missing beats to visually assess whether flagged gaps were accurate. By analyzing these visual outputs, I was able to troubleshoot my code and fix the conditions for detecting peaks and missing beats.

Authors and Acknowledgment
Show your appreciation to those who have contributed to the project.
Authors: Mark DeMonte, Julia Morgan, Simon Stryszak

# Checkpoint A

Description 

This program allows a physician to load, plot, and analyze sleep study data for patients over a specific time period. The input data can include ECG, blood pressure (BP), respiration (Resp), and blood oxygen saturation (SO2). The program generates a visual report and calculates key metrics to aid in diagnosing sleep-related issues, such as apnea and hypoxia. It also generates a detailed PDF report summarizing the analysis results and providing plots of the data.

Background

Features
Interactive File Selection: The application begins by prompting the user to select a sleep study data file via a graphical file dialog, making it user-friendly and easy to operate.


Flexible Signal Processing: Automatically detects and extracts key physiological signals—including ECG, blood pressure, blood oxygen saturation, and nasal respiration—from CSV-formatted sleep study data, based on column headers.


Signal Identification and Handling: Checks which physiological signals are present in the uploaded file and processes only the available data, increasing compatibility with varied datasets.

Usage

Run 
Select the Input Data File: A file dialog will open. Select a CSV file with sleep study data. The CSV should contain at least the "time" column and one of the following: ECG, BP, Resp, SO2.

Specify Analysis Range: You will be prompted to enter a start and end time for analysis. If no value is entered, the full data set will be used.

Analysis: After selecting the range, the program will calculate the required metrics, generate plots, and compile the results into a PDF report.

PDF Report: The output PDF will be saved with the same name as the input CSV file but with a .pdf extension.

Testing