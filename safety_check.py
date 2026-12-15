import hashlib
import json
from pathlib import Path

baseline_file = Path("baseline.json")

digest1 = Path("/Users/macbook/Documents/monitored file a.txt")
digest2 = Path("/Users/macbook/Documents/monitored file b.txt")

def get_file_hash(filepath):
    data = Path(filepath).read_bytes()
    return hashlib.sha256(data).hexdigest()

saved_hashes = json.loads(baseline_file.read_text()) if baseline_file.exists() else {}

for file_path in [digest1, digest2]:
    key = str(file_path)
    current_hash = get_file_hash(file_path)
    old_hash = saved_hashes.get(key)

    if old_hash is None:
        print(f"NEW: {file_path.name} -> Baseline saved!")
    elif current_hash != old_hash:
        print(f"CHANGED: {file_path.name} was modified!")
    else:
        print(f"OK: {file_path.name} is unchanged.")

    saved_hashes[key] = current_hash

baseline_file.write_text(json.dumps(saved_hashes, indent=2))
