import hashlib

class HashValidator:
    """
    Calculates file hashes in memory-efficient way.
    """

    def calculate_hash(self, file_path, chunk_size=4096):
        """
        Returns SHA-256 hash of the file.
        """
        sha256 = hashlib.sha256()
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                sha256.update(chunk)
        return sha256.hexdigest()
