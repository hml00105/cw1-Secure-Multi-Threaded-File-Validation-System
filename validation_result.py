from datetime import datetime

class ValidationResult:
    """
    Class to store the validation result of a single file.
    """

    def __init__(self, filename, file_path, hash_value, status, thread_id):
        self.filename = filename            # Name of the file
        self.file_path = file_path          # Full path
        self.hash_value = hash_value        # SHA-256 hash of file
        self.status = status                # 'Valid' or 'Suspicious'
        self.thread_id = thread_id          # Thread that processed the file
        self.timestamp = datetime.now()     # Time of validation

    def to_dict(self):
        """
        Return result as dictionary (useful for CSV/JSON export)
        """
        return {
            "filename": self.filename,
            "file_path": self.file_path,
            "hash_value": self.hash_value,
            "status": self.status,
            "thread_id": self.thread_id,
            "timestamp": self.timestamp.strftime("%Y-%m-%d %H:%M:%S")
        }

    def __str__(self):
        """
        Nice readable string for printing
        """
        return f"{self.filename} | {self.status} | {self.hash_value} | {self.thread_id} | {self.timestamp}"
