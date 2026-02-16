from concurrent.futures import ThreadPoolExecutor, as_completed


class ThreadManager:
    """
    Handles multithreaded execution of file validation tasks.
    """

    def __init__(self, max_workers=4):
        # Default 4 threads (can be changed if needed)
        self.max_workers = max_workers

    def process_files(self, files, worker_function):
        """
        Run validation using a pool of threads.
        """
        results = []

        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            future_to_file = {
                executor.submit(worker_function, file): file for file in files
            }

            for future in as_completed(future_to_file):
                try:
                    result = future.result()
                    results.append(result)
                except Exception:
                    # Ignore crashed tasks (engine already handles errors)
                    pass

        return results
