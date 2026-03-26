# This script will be called with the JSON piped in
import sys, json
data = json.load(sys.stdin)
with open("/Users/grahamcohen/Documents/2026/Other stuff.../Sciences Po Course Planner Website/courses.json", "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"Written {len(json.dumps(data))} bytes")
