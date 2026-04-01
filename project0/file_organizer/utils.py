from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_file_extension(file_path):
    return file_path.suffix.lower()