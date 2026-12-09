import json

with open(r'C:\Users\FIVE STAR COMPUTER\.gemini\antigravity\brain\9d461925-190a-40e8-8890-12eb25141ad2\.system_generated\logs\transcript.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        data = json.loads(line)
        idx = data.get('step_index')
        if idx in [47, 58, 70]:
            print(f"STEP {idx}: {data.get('content')}\n")

