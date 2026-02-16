import json
import os
from datetime import datetime

class ResultLogger:
    """
    Handles saving and loading validation results to/from JSON.
    """

    def __init__(self, output_dir="output"):
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def save_results(self, results):
        """
        Save validation results to a timestamped JSON file.
        :param results: list of ValidationResult objects
        """
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        file_path = os.path.join(self.output_dir, f"validation_results_{timestamp}.json")

        data = [result.to_dict() for result in results]

        with open(file_path, "w") as f:
            json.dump(data, f, indent=4)

        return file_path

    def load_results(self, file_path):
        """
        Load results from a JSON file.
        """
        with open(file_path, "r") as f:
            return json.load(f)
