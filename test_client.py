import os
import requests
import json

script_dir = os.path.dirname(os.path.abspath(__file__))
scene_path = os.path.join(script_dir, 'scene.png')
target_path = os.path.join(script_dir, 'target.png')

url = "http://localhost:8000/api/analyze"

with open(scene_path, 'rb') as sf, open(target_path, 'rb') as tf:
    files = {
        'scene': ('scene.png', sf, 'image/png'),
        'target': ('target.png', tf, 'image/png')
    }
    print("Sending analysis request to FastAPI server...")
    response = requests.post(url, files=files)

print("Status Code:", response.status_code)
if response.status_code == 200:
    res_data = response.json()
    print("\n--- Pattern Matching Results ---")
    print("Detection Method:", res_data.get("detection_method"))
    print("Number of Candidates Found:", res_data.get("quantum_info", {}).get("n_candidates"))
    print("Best Classical Match Index:", res_data.get("best_classical"))
    print("Confidence Score:", res_data.get("confidence"))
    print("Grover Confirmed Match Index:", res_data.get("grover_index"))
    print("Qubits Used:", res_data.get("n_qubits"))
    print("Iterations Run:", res_data.get("grover_iterations"))
    print("Grover Quantum Info State Space:", res_data.get("quantum_info", {}).get("state_space"))
    print("Top Quantum States:")
    for state in res_data.get("quantum_info", {}).get("top_states", []):
        print(f"  State '{state['state']}': {state['count']} shots")
    print("Timing Breakdown (ms):", json.dumps(res_data.get("timing"), indent=2))
else:
    print("Error:", response.text)
