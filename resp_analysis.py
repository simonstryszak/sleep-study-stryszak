from data import (time_resp_1, time_resp_2, time_resp_3, flow_resp_1, flow_resp_2, flow_resp_3)
import json


def analyze_respiration(time_data, flow_data):
    if not time_data or not flow_data or len(time_data) != len(flow_data):
        return [None, None, None, None, None, None]
    duration = time_data[-1] - time_data[0]
    min_flow = min(flow_data)
    max_flow = max(flow_data)
    width = int(duration/8)
    breaths = []
    for i in range(1, len(flow_data) - 1):
        if i + width < len(flow_data):
            p = 1  # Reset p for each i
            t = 1
            while t < width:
                if flow_data[i - p] < flow_data[i] > flow_data[i + p]:
                    if flow_data[i - (p+1)] < flow_data[i] > flow_data[i + (p+1)]:
                        if flow_data[i - (p+2)] < flow_data[i] > flow_data[i + (p+2)]:
                            if flow_data[i - (p+3)] < flow_data[i] > flow_data[i + (p+3)]:
                                print('left: ', flow_data[i - width], ' ')
                                print('center: ', flow_data[i], ' ')
                                print('right: ', flow_data[i + width], ' ')
                                breaths.append(time_data[i])
                    t +=1
                    break
                else:
                    t+=1
                    break
                

    num_breaths = len(breaths)
    avg_resp_rate = (num_breaths / (breaths[-1] - breaths[0])) * 60 if num_breaths > 1 else None
    apnea_event = any(breaths[i] - breaths[i-1] >= 10 for i in range(1, num_breaths))
    return [duration, min_flow, max_flow, num_breaths, avg_resp_rate, apnea_event]

def main():
    datasets = [
        (time_resp_1, flow_resp_1),
        (time_resp_2, flow_resp_2),
        (time_resp_3, flow_resp_3)
    ]
    index = 1
    for data in datasets:
        time_data, flow_data = data
        results = analyze_respiration(time_data, flow_data)
        output_filename = f"resp_results_{index}.json"
        with open(output_filename, "w") as f:
            json.dump(results, f)
        index += 1  
    
if __name__ == "__main__":
    main()

main()