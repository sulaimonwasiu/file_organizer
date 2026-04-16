from datetime import datetime
from pathlib import Path
import hashlib
import os
import time
import re
from pypdf import PdfReader

from file_organizer.config import WATCH_FOLDER, FILE_CATEGORIES


def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")


def get_file_extension(file_path):
    return file_path.suffix.lower()


def calculate_file_hash(file_path, chunk_size=8192):
    hash_md5 = hashlib.md5()
    with open(file_path, "rb") as f:
        while chunk := f.read(chunk_size):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def get_unique_filename(target_folder, filename):
    base = Path(filename).stem
    ext = Path(filename).suffix

    counter = 1
    new_name = filename

    while (target_folder / new_name).exists():
        new_name = f"{base}_{counter}{ext}"
        counter += 1

    return new_name


def is_file_ready(path, wait_time=2):
    try:
        initial_size = os.path.getsize(path)
        time.sleep(wait_time)
        return os.path.getsize(path) == initial_size
    except Exception:
        return False


def get_category_folders():
    return set(FILE_CATEGORIES.keys()) | {"Others", "Research"}


def is_already_organized(file_path: Path):
    try:
        relative = file_path.relative_to(WATCH_FOLDER)
        return relative.parts[0] in get_category_folders()
    except ValueError:
        return False


def extract_text(file_path):
    try:
        # Try to read as PDF first
        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages[:5]:  # only first 5 pages
            text += page.extract_text() or ""

        return text.strip()
    except:
        # Fallback: try to read as plain text
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()[:5000]  # limit text length
        except:
            return ""
    

def strip_existing_timestamp(filename: str) -> str:
    pattern = r"^(\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}_)+"
    return re.sub(pattern, "", filename)
    
