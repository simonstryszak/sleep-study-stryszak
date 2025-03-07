
from data import (time_resp_1, time_resp_2, time_resp_3, flow_resp_1, flow_resp_2, flow_resp_3)
import json


def analyze_respiration(time_data, flow_data):
    if not time_data or not flow_data or len(time_data) != len(flow_data):
        return [None, None, None, None, None, None]
    
    duration = time_data[-1] - time_data[0]
    min_flow = min(flow_data)
    max_flow = max(flow_data)
    
    # Identify breaths (flow rate crossing zero from negative to positive)
    breaths = [time_data[i] for i in range(1, len(flow_data)) if flow_data[i-1] < 0 and flow_data[i] >= 0]
    num_breaths = len(breaths)
    
    avg_resp_rate = (num_breaths / (breaths[-1] - breaths[0])) * 60 if num_breaths > 1 else None
    
    apnea_event = any(breaths[i] - breaths[i-1] >= 10 for i in range(1, num_breaths))
    
    return [duration, min_flow, max_flow, num_breaths, avg_resp_rate, apnea_event]

def main():
    datasets = [(time_resp_1, flow_resp_1), (time_resp_2, flow_resp_2), (time_resp_3, flow_resp_3)]
    
    for i, (time_data, flow_data) in enumerate(datasets, 1):
        results = analyze_respiration(time_data, flow_data)
        
        with open(f"resp_results_{i}.json", "w") as f:
            json.dump(results, f)
    
if __name__ == "__main__":
    main()
