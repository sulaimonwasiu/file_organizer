from datetime import datetime
import time, os
from pathlib import Path
from config import WATCH_FOLDER, FILE_CATEGORIES

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_file_extension(file_path):
    return file_path.suffix.lower()

def is_file_ready(path, wait_time=2):
    initial_size = os.path.getsize(path)
    time.sleep(wait_time)
    return os.path.getsize(path) == initial_size
