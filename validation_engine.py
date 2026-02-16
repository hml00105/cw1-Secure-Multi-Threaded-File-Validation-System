import os
import threading

from core.file_scanner import FileScanner
from core.hash_validator import HashValidator
from core.thread_manager import ThreadManager
from models.validation_result import ValidationResult
from persistence.baseline_manager import BaselineManager


class ValidationEngine:
    """
    Main engine that coordinates scanning, hashing, threading,
    and integrity comparison using a trusted baseline.
    """

    def __init__(self):
        self.scanner = FileScanner()
        self.validator = HashValidator()
        self.thread_manager = ThreadManager()
        self.baseline_manager = BaselineManager()

    def validate_file(self, file_path):
        """
        Validate a single file safely (handles edge cases).
        """
        try:
            file_hash = self.validator.calculate_hash(file_path)
            thread_id = threading.get_ident()

            return ValidationResult(
                file_path=file_path,
                hash_value=file_hash,
                status="SCANNED",   # temporary status (decided later)
                filename=os.path.basename(file_path),
                thread_id=thread_id
            )

        except Exception:
            thread_id = threading.get_ident()

            return ValidationResult(
                file_path=file_path,
                hash_value="ERROR",
                status="ERROR",
                filename=os.path.basename(file_path),
                thread_id=thread_id
            )

    def validate_directory(self, root_path):
        """
        Scan directory and validate all files using multithreading.
        Then compare against baseline to detect tampering.
        """

        print("Scanning started...")

        # Step 1 — Scan files
        files = self.scanner.get_files(root_path)

        # Step 2 — Run multithreaded validation
        results = self.thread_manager.process_files(files, self.validate_file)

        # Step 3 — Load trusted baseline
        baseline = self.baseline_manager.load_baseline()

        # FIRST RUN → create trusted baseline
        if not baseline:
            print("No baseline found. Creating trusted baseline...")
            new_baseline = {}

            for result in results:
                if result.status != "ERROR":
                    new_baseline[result.file_path] = result.hash_value
                    result.status = "VALID"

            self.baseline_manager.save_baseline(new_baseline)
            return results

        # SECOND RUN → compare hashes
        for result in results:

            if result.status == "ERROR":
                continue

            expected_hash = baseline.get(result.file_path)

            if expected_hash is None:
                result.status = "NEW FILE"

            elif expected_hash != result.hash_value:
                result.status = "CORRUPTED"

            else:
                result.status = "VALID"

        return results
