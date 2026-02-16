import unittest
import os
from core.hash_validator import HashValidator
from core.file_scanner import FileScanner
from core.validation_engine import ValidationEngine

class TestEdgeCases(unittest.TestCase):
    def setUp(self):
        self.engine = ValidationEngine()
        self.validator = HashValidator()

    def tearDown(self):
        # Clean up any files or folders created
        if os.path.exists("protected.txt"):
            os.chmod("protected.txt", 0o666)  # restore permissions
            os.remove("protected.txt")
        if os.path.exists("large_file.txt"):
            os.remove("large_file.txt")
        if os.path.exists("empty_folder"):
            os.rmdir("empty_folder")

    def test_empty_folder(self):
        os.makedirs("empty_folder", exist_ok=True)
        scanner = FileScanner("empty_folder")
        files = scanner.scan_files()
        self.assertEqual(len(files), 0)

    def test_read_protected_file(self):
        with open("protected.txt", "w") as f:
            f.write("Can't read this!")
        os.chmod("protected.txt", 0o000)  # no permissions

        # Some systems may raise an exception; treat any failure as "ERROR"
        try:
            result = self.engine.validate_file("protected.txt")
            status = result.status
        except Exception:
            status = "ERROR"

        self.assertEqual(status, "ERROR")

    def test_large_file(self):
        with open("large_file.txt", "w") as f:
            f.write("A" * 10_000_000)  # 10MB file
        result = self.engine.validate_file("large_file.txt")
        self.assertEqual(result.status, "VALID")

if __name__ == "__main__":
    unittest.main()
