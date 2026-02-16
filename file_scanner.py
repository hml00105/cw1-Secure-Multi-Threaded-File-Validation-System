import os


class FileScanner:
    """
    Responsible for interacting with the OS and collecting files.
    """

    def __init__(self):
        pass  # No root_path here (engine provides it later)

    def get_files(self, root_path):
        """
        Traverse directory and collect all file paths.
        """
        file_list = []

        for foldername, _, filenames in os.walk(root_path):
            for filename in filenames:
                full_path = os.path.join(foldername, filename)
                file_list.append(full_path)

        return file_list

