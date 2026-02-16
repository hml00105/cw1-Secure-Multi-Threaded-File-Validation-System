import unittest
import os
import hashlib
from core.hash_validator import HashValidator
from core.file_scanner import FileScanner
from core.validation_engine import ValidationEngine

class TestHashValidator(unittest.TestCase):
    def setUp(self):
        self.validator = HashValidator()
        # Create a temporary test file
        self.test_file = "test_file.txt"
        with open(self.test_file, "w") as f:
            f.write("Hello World!")  # Content for hash calculation

    def tearDown(self):
        os.remove(self.test_file)

    def test_calculate_hash(self):
        hash_value = self.validator.calculate_hash(self.test_file)
        # Dynamically calculate expected hash
        with open(self.test_file, "rb") as f:
            expected_hash = hashlib.sha256(f.read()).hexdigest()
        self.assertEqual(hash_value, expected_hash)

class TestFileScanner(unittest.TestCase):
    def setUp(self):
        # Create temporary folder with files
        self.folder = "test_folder"
        os.makedirs(self.folder, exist_ok=True)
        for i in range(3):
            with open(f"{self.folder}/file{i}.txt", "w") as f:
                f.write(f"Test file {i}")

    def tearDown(self):
        # Remove files and folder
        for f in os.listdir(self.folder):
            os.remove(os.path.join(self.folder, f))
        os.rmdir(self.folder)

    def test_scan_files(self):
        scanner = FileScanner(self.folder)
        files = scanner.scan_files()
        self.assertEqual(len(files), 3)

class TestValidationEngine(unittest.TestCase):
    def setUp(self):
        self.engine = ValidationEngine()
        self.test_file = "engine_test.txt"
        with open(self.test_file, "w") as f:
            f.write("Validation Engine Test")

    def tearDown(self):
        os.remove(self.test_file)

    def test_validate_file(self):
        result = self.engine.validate_file(self.test_file)
        self.assertEqual(result.status, "VALID")
        self.assertEqual(result.filename, "engine_test.txt")

if __name__ == "__main__":
    unittest.main()
