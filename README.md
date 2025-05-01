# Sleep Study 002

<<<<<<< HEAD
## Description
The problem is that sleep studies produce so much data that must be analyzed accurately by a healthcare provider. We want to streamline this process in order to improve patient outcomes and diagnose sleep conditions. 

## Background

A sleep study develops data collected from various bodily functions, including heart rate, blood oxygen saturation, respiration, and blood pressure. It's purpose is to then develop a diagnosis for the patient from a variety of sleeping disorders, including apnea or hypoxia. 

=======

Sleep Study 002

# Sleep Study 002

## Description
Sleep studies, tests that collect data as a patient sleeps in order to monitor and diagnose sleep conditions, produce immense amounts of data that must be analyzed by a healthcare provider. We want to streamline this process in order to improve patient outcomes and diagnose sleep conditions. 

## Background

A sleep study develops data collected from various bodily functions, including heart rate, blood oxygen saturation, respiration, and blood pressure. It's purpose is to then develop a diagnosis for the patient from a variety of sleeping disorders, including apnea or hypoxia.

>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802
Electrocardiograms (ECG): Measures electrical activity of the heart, detecting abnormalities like arrhythmias.
Blood Pressure (BP): Tracks systolic and diastolic pressure changes to assess cardiovascular function.
Respiration (Breathing Rate & Flow): Identifies irregular breathing patterns and apnea events, which are crucial for diagnosing conditions like sleep apnea.
Oxygen Saturation: A measure of hemoglobin running through the blood.

By analyzing these signals, we can identify patterns and anomalies that indicate potential sleep disorders.

Electrocadiagrams (ECGs) are used to monitor heart health during sleep based on the electrical activity of the heart. Each time the heart beats, it has an electrical impulse that is recorded by sensors attached to the chest. Blood pressure is measured using a blood pressure cuff. Blood pressure is the force that the blood pushes against the arteries of the walls with as the blood pumps. Also, respiration rates are monitored to detect irregular breathing patterns that could be linked with conditions like sleep apnea. Oxygen sautration is measured using a pulse oximeter or with an arterial blood gas (ABG) test.

<<<<<<< HEAD
## Features 

Get data functions: load data from a file into an array or list

Analyze functions: given an list of data, calculate desired outputs (minimum, maximum, average, # breaths) as well as diagnosis (apnea, hypoxia)

Plot Functions: Given lists of bodily function data, plot against time in a desired format

Output functions: Output analysis results in desired format, whether in a json file, pdf, or graph

Main functions: run entire length of code with given inputs, coordinating outputs of functions with inputs of others

## Usage

### Checkpoint A
=======
## Features
>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802

Get data functions: load data from a file into an array or list

<<<<<<< HEAD
Simon - Respiratory Analysis

My function operates by importing 2 data sets: flow and time. Both pieces of data are stored in lists. Using this data, my function outputs the maximum and minimum flow rate, the duration of the test, the number of breaths taken in the time span, and the average breath flow. It stores these value in 3 respective json files, each corresponding to the 3 tests run. 
=======
Analyze functions: given an list of data, calculate desired outputs (minimum, maximum, average, # breaths) as well as diagnosis (apnea, hypoxia)

Plot Functions: Given lists of bodily function data, plot against time in a desired format

Output functions: Output analysis results in desired format, whether in a json file, pdf, or graph

Main functions: run entire length of code with given inputs, coordinating outputs of functions with inputs of others

## Usage
### Checkpoint A
The input to the function is a csv file selected by the user, the user also gets to select the time frame of the signals they want analyzed. The user can chose to leave this section blank as well and by default, the entire time frame will be anlayzed. 
The output to the funciton is a pdf document that is created within the main directory. 

Our file is seperated into 8 functions:
select_file: prompts user to select a desired data file and load it into the program
get_plot_data: iterate through given file and create lists for each data set given (times, bp, o2...), and plot the data in notepad.
find_times: prompt user to enter desired time frame for data analysis
plotGraph: plot graph as save path
create_summary: save a summary of data results in a pdf
export_pdf: save the summary and plot path as a pdf for user

main: run all functions of coding, using outputs of select file as inputs of get_plot_data. Return errors if no file is selected.


### Checkpoint B

The function in checkpoint B takes the data in the form of a csv file and imports, plots, and anyalyzes the data
in order to accurately produce sleep disorder diagnoses. All of these functions occur when you put the file name into the main function, and the data within is converted to numpy arrays correlating to the four data types produced in a sleep study (times, ECGs, BP, O2, and respiration rates). The diagnoses and data is returned in a dictionary based on values collected from interpreting peaks and distance between peaks in the grapphs of ECG, BP, 02, and respiration rates versus time. If no appnea or hypoxia events were detected during the sleep study, the function returns "normal sleep", otherwise the appropriate diagnoses is
returend. 

### Checkpoint C

Julia Morgan- ECG Analysis

The program is run by importing the data sets into the main function in pairs corresponding to each ECG trial. The function expects the parameters of time stamps and voltage recorded by the ECG, these inputs should be stored in lists. The output to expect is a json file that includes all of the calculations (minimum voltage, maximum voltage, number of beats, etc) in a dictionary with labels for each output value.

Simon - Respiratory Analysis

My function operates by importing 2 data sets: flow and time. Both pieces of data are stored in lists. Using this data, my function outputs the maximum and minimum flow rate, the duration of the test, the number of breaths taken in the time span, and the average breath flow. It stores these value in 3 respective json files, each corresponding to the 3 tests run.
>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802


Mark DeMonte - Blood Pressure Analysis

The program is run by importing the datasets of blood pressure readings and their corresponding time stamps into the main function. These inputs should be stored in lists. The function processes the data to identify maximum and minimum pressure values, the duration of the test, the number of diastolic pressure points, and the average systolic and diastolic pressures. It also detects missing beats if there are significant time gaps between peaks. The output is a JSON file that includes all of these calculations into three lists, each corresponding to the 3 test runs.

<<<<<<< HEAD
### Checkpoint B 

The function in checkpoint B takes the data in the form of a csv file and imports, plots, and anyalyzes the data
in order to accurately produce sleep disorder diagnoses. All of these functions occur when you put the file name into the main function, and the data within is converted to numpy arrays correlating to the four data types produced in a sleep study (times, ECGs, BP, O2, and respiration rates). The diagnoses and data is returned in a dictionary based on values collected from interpreting peaks and distance between peaks in the grapphs of ECG, BP, 02, and respiration rates versus time. If no appnea or hypoxia events were detected during the sleep study, the function returns "normal sleep", otherwise the appropriate diagnoses is 
returend. 

### Checkpoint A

Our file is seperated into 8 functions: 
select_file: prompts user to select a desired data file and load it into the program
get_plot_data: iterate through given file and create lists for each data set given (times, bp, o2...), and plot the data in notepad. 
find_times: prompt user to enter desired time frame for data analysis
plotGraph: plot graph as save path
create_summary: save a summary of data results in a pdf 
export_pdf: save the summary and plot path as a pdf for user

main: run all functions of coding, using outputs of select file as inputs of get_plot_data. Return errors if no file is selected.

## Testing
=======

## Testing 

### Checkpoint A+B Testing

We tested our data using data files provided to us for our previous checkpoints. Using these files and our outputs from previous milestones, we compared our Checkpoint A results with our previous results to ensure apnea and hypoxia diagnosis were correct. Additionally, we could calculate number of apnea events ourselves given a graph of the data, seeing where 10 seconds respiratory breaks occur. In summary, we used numerical testing methods and well as graphical analysis to ensure that our outputs were correct. We created graphs that displayed what peaks were being picked up by each function and we checked these for every signal to make sure that all of the features of the graphs were being properly accounted for. 


### Checkpoint C
>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802

Julia Morgan
To test my code, I compared the numerical outputs to the provided jpeg graphs of each data set. For example, to test data set one I compared the results from the file ecg_results_1.json to ecg_data_1.jpeg. I was able to confirm that the minimum and maxiumum values of voltage were correct by locating them on the graph. I counted the number of peaks over 0.2 in order to ensure that I had the correct number of heart beats. Visually, I was able to tell that there was not a skipped beat. I had to calculate the average beats per minute to compare to the data found by the format.

Simon
My function determines the number of breaths by finding local minima and maxima using trends in the flow list to calculate when the value is increasing or decreasing. This code can be used to find relevant pieces of data within a respiration analysis. This is a useful tool in developing a diagnosis for sleep apnea, one of the outputs of my function. Using a calculation with respective inputs calculated through my function, a generalized diagnosis for sleep apnea can be made

Mark DeMonte
To validate my code, I plotted the blood pressure data alongside the identified systolic and diastolic peaks with matlab to ensure they aligned with expected values. I compared my calculated minimum and maximum pressures to the plotted data and confirmed that they were correct. Additionally, I plotted missing beats to visually assess whether flagged gaps were accurate. By analyzing these visual outputs, I was able to troubleshoot my code and fix the conditions for detecting peaks and missing beats.

<<<<<<< HEAD
## Checkpoint A+B

We tested our data using data files provided to us for our previous checkpoints. Using these files and our outputs from previous milestones, we compared our Checkpoint A results with our previous results to ensure apnea and hypoxia diagnosis were correct. Additionally, we could calculate number of apnea events ourselves given a graph of the data, seeing where 10 seconds respiratory breaks occur. 
=======
>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802



## Authors and Acknowledgment

<<<<<<< HEAD
Mark DeMonte, Julia Morgan, Simon Stryszak
=======
Mark DeMonte, Julia Morgan, Simon Stryszak

Thank you to Professor Lipp and her team of TAs! 
>>>>>>> 76be4863c1bba9f418526eb225ea739b16f4f802
