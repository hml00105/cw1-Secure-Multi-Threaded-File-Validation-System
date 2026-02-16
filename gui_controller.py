import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import threading

from core.validation_engine import ValidationEngine
from persistence.result_logger import ResultLogger


class GUIController:
    def __init__(self, root):
        self.root = root
        self.root.title("Secure Multi-Threaded File Validation System")
        self.root.geometry("700x500")

        self.selected_folder = None
        self.engine = ValidationEngine()
        self.logger = ResultLogger()

        self.create_widgets()

    def create_widgets(self):
        # Folder Selection
        self.select_btn = tk.Button(self.root, text="Select Folder", command=self.select_folder)
        self.select_btn.pack(pady=10)

        self.folder_label = tk.Label(self.root, text="No folder selected", fg="blue")
        self.folder_label.pack()

        # Start Button
        self.start_btn = tk.Button(self.root, text="Start Validation", command=self.start_validation)
        self.start_btn.pack(pady=10)

        # Output Console
        self.output_box = scrolledtext.ScrolledText(self.root, width=80, height=20)
        self.output_box.pack(pady=10)

    def select_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            self.selected_folder = folder
            self.folder_label.config(text=folder)

    def start_validation(self):
        if not self.selected_folder:
            messagebox.showerror("Error", "Please select a folder first.")
            return

        # Run validation in separate thread so GUI doesn't freeze
        thread = threading.Thread(target=self.run_validation)
        thread.start()

    def run_validation(self):
        self.output_box.insert(tk.END, "Scanning started...\n")

        results = self.engine.validate_directory(self.selected_folder)

        save_path = self.logger.save_results(results)

        for result in results:
            self.output_box.insert(tk.END, f"{result.file_path} -> {result.status}\n")

        self.output_box.insert(tk.END, f"\nResults saved to: {save_path}\n")
        messagebox.showinfo("Completed", "Validation Finished Successfully!")
