# organizer.py

from pathlib import Path
import shutil
from config import WATCH_FOLDER, FILE_CATEGORIES
from utils import get_timestamp, get_file_extension, is_file_ready
import logging

def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"

def organize_file(file_path: Path):
    if not file_path.is_file():
        return

    ext = get_file_extension(file_path)
    category = get_category(ext)

    target_folder = WATCH_FOLDER / category
    target_folder.mkdir(exist_ok=True)

    timestamp = get_timestamp()
    new_name = f"{timestamp}_{file_path.name}"
    target_path = target_folder / new_name

    try:
        shutil.move(str(file_path), str(target_path))
        logging.info(f"Moved {file_path} → {target_path}")
    except Exception as e:
        logging.error(f"Error moving {file_path}: {e}")

def organize_all():

    for file in WATCH_FOLDER.iterdir():
        if file.is_file():
            try:
                if is_file_ready(str(file)):
                    organize_file(file)
                else:
                    logging.warning(f"Skipping (not ready): {file}")
            except Exception as e:
                logging.error(f"Error processing {file}: {e}")