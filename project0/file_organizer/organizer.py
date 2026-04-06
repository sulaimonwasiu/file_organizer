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
    is_already_organized,
    is_file_ready,
    strip_existing_timestamp
)
from file_organizer.classifier import classify_text


def get_category(extension: str) -> str:
    """Get the category for a given file extension."""
    for category, extensions in FILE_CATEGORIES.items():
        if extension in extensions:
            return category
    return "Others"


def classify_file(file_path: Path) -> Path:
    """Classify a file based on its extension and content."""
    ext = get_file_extension(file_path)
    text = extract_text(file_path)
    ai_category = classify_text(text)

    if ai_category != "Others":
        category = Path("Research") / ai_category
    else:
        category = Path(get_category(ext))
    return category


def find_duplicate(target_folder: Path, file_hash: str) -> Path | None:
    """Find a duplicate file in the target folder based on hash."""
    for existing_file in target_folder.iterdir():
        if existing_file.is_file():
            try:
                if calculate_file_hash(existing_file) == file_hash:
                    return existing_file
            except Exception:
                continue
    return None


def organize_file(file_path: Path) -> None:
    """Organize a single file into the appropriate category folder."""
    if not file_path.is_file():
        return

    if is_already_organized(file_path):
        return

    category = classify_file(file_path)
    target_folder = WATCH_FOLDER / category
    target_folder.mkdir(parents=True, exist_ok=True)

    try:
        file_hash = calculate_file_hash(file_path)
    except Exception as e:
        logging.error(f"Failed to calculate hash for {file_path}: {e}")
        return

    duplicate = find_duplicate(target_folder, file_hash)
    if duplicate:
        logging.info(f"Duplicate found, removing {file_path}")
        file_path.unlink()
        return

    timestamp = get_timestamp()
    clean_name = strip_existing_timestamp(file_path.name)
    base_name = f"{timestamp}_{clean_name}"
    unique_name = get_unique_filename(target_folder, base_name)
    target_path = target_folder / unique_name

    try:
        shutil.move(str(file_path), str(target_path))
        logging.info(f"Organized {file_path} to {target_path}")
    except Exception as e:
        logging.error(f"Failed to move {file_path} to {target_path}: {e}")


def organize_all() -> None:
    """Organize all files in the watch folder."""
    for file_path in WATCH_FOLDER.iterdir():
        if file_path.is_file():
            try:
                if is_file_ready(str(file_path)):
                    organize_file(file_path)
            except Exception as e:
                logging.error(f"Error processing {file_path}: {e}")