# READ ME
#edits 
##edits
Title of your Project
Sleep Study 002

Description
What problem are you solving?

The problem is that a sleep study produces so much data that must be analyzed accurately by a healthcare provider. We want to streamline this process in order to improve patient outcomes and diagnose sleep conditions. 

Background
What is the context for your project? What are the scientific principles behind your project?

Sleep studies are data collection methods to analyze a patient's sleep health and diagnose sleep disorders. Patients are monitored closely during these studies through a variety of methods. Electrocadiagrams (ECGs) are used to monitor heart health during sleep based on the electrical activity of the heart. Each time the heart beats, it has an electrical impulse that is recorded by sensors attached to the chest. Blood pressure is measured using a blood pressure cuff. Blood pressure is the force that the blood pushes against the arteries of the walls with as the blood pumps. 

Usage
A header for each team members role, then:
How to run team member's program. How to input data and what kind of output to expect.

Julia Morgan- ECG Analysis: 
The program is run by importing the data sets into the main function. The function expects the parameters time of ECG and voltage recorded by the ECG. The output to expect is a json file that includes all of the calculations (minimum voltage, maximum voltage, number of beats, etc) in a dictionary. 

Simon

Mark 

Testing
Describe what testing you have done on your code, and how you know your code meets all C Milestone requirements from these test cases.

Julia Morgan
To test my code, I compared the numerical outputs to the provided jpeg graphs of each data set. For example, to test data set one I compared the results from the file ecg_results_1.json to ecg_data_1.jpeg. I was able to confirm that the minimum and maxiumum values of voltage were correct by locating them on the graph. I counted the number of peaks over 0.2 in order to ensure that I had the correct number of heart beats. Visually, I was able to tell that there was not a skipped beat. I had to calculate the average beats per minute to compare to the data found by the format. 


Authors and Acknowledgment
Show your appreciation to those who have contributed to the project.
Authors: Mark DeMonte, Julia Morgan, Simon Stryszak
Acknowledgement: Professor Lipp and teaching staff. 