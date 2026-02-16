import json
import os

class BaselineManager:
    def __init__(self, baseline_path="output/baseline_hashes.json"):
        self.baseline_path = baseline_path

    def baseline_exists(self):
        return os.path.exists(self.baseline_path)

    def load_baseline(self):
        if not self.baseline_exists():
            return {}
        with open(self.baseline_path, "r") as f:
            return json.load(f)

    def save_baseline(self, data):
        os.makedirs(os.path.dirname(self.baseline_path), exist_ok=True)
        with open(self.baseline_path, "w") as f:
            json.dump(data, f, indent=4)
