import shutil
import logging
from pathlib import Path

from file_organizer.config import WATCH_FOLDER, FILE_CATEGORIES
from file_organizer.utils import (
    get_timestamp,
    get_file_extension,
    calculate_file_hash,
    get_unique_filename,
    extract_text,
    is_already_organized
)
from file_organizer.classifier import classify_text


def get_category(extension):
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def organize_file(file_path: Path):
    if not file_path.is_file():
        return

    # 🚫 Prevent reprocessing
    if is_already_organized(file_path):
        return

    ext = get_file_extension(file_path)

    # 🧠 AI classification
    text = extract_text(file_path)
    ai_category = classify_text(text)

    if ai_category != "Others":
        category = Path("Research") / ai_category
    else:
        category = Path(get_category(ext))

    target_folder = WATCH_FOLDER / category
    target_folder.mkdir(parents=True, exist_ok=True)

    try:
        file_hash = calculate_file_hash(file_path)
    except Exception as e:
        logging.error(f"Hashing failed for {file_path}: {e}")
        return

    # 🔍 Duplicate detection
    for existing_file in target_folder.iterdir():
        if existing_file.is_file():
            try:
                if calculate_file_hash(existing_file) == file_hash:
                    logging.info(f"Duplicate found, deleting: {file_path}")
                    file_path.unlink()
                    return
            except Exception:
                continue

    # 🏷️ Smart rename
    timestamp = get_timestamp()
    base_name = f"{timestamp}_{file_path.name}"
    unique_name = get_unique_filename(target_folder, base_name)
    target_path = target_folder / unique_name

    try:
        shutil.move(str(file_path), str(target_path))
        logging.info(f"Moved {file_path} → {target_path}")
    except Exception as e:
        logging.error(f"Error moving {file_path}: {e}")


def organize_all():
    from utils import is_file_ready

    for file in WATCH_FOLDER.iterdir():
        if file.is_file():
            try:
                if is_file_ready(str(file)):
                    organize_file(file)
            except Exception as e:
                logging.error(f"Error processing {file}: {e}")