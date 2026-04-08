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

# 🆕 NEW: database functions
from file_organizer.database import (
    get_file_by_hash,
    save_file_record,
    #insert_file,
    update_file_record
)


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
        folder_path = Path("Research") / ai_category
        db_category = ai_category
    else:
        folder_path = Path(get_category(ext))
        db_category = get_category(ext)

    return db_category, folder_path


def organize_file(file_path: Path) -> None:
    """Organize a single file into the appropriate category folder."""
    if not file_path.is_file():
        return

    if is_already_organized(file_path):
        return

    # -----------------------------
    # 📂 Classification
    # -----------------------------
    # category = classify_file(file_path)
    db_category, folder_path = classify_file(file_path)
    

    target_folder = WATCH_FOLDER / folder_path
    target_folder.mkdir(parents=True, exist_ok=True)

    # -----------------------------
    # 🧠 Compute hash
    # -----------------------------
    try:
        file_hash = calculate_file_hash(file_path)
    except Exception as e:
        logging.error(f"Failed to calculate hash for {file_path}: {e}")
        return

    # -----------------------------
    # 🧠 SMART DUPLICATE LOGIC (DB-based)
    # -----------------------------
    record = get_file_by_hash(file_hash)

    if record:
        file_id, existing_filename, existing_path = record
        existing_path = Path(existing_path)

        # ✅ CASE 1: File exists physically
        if existing_path.exists():
            logging.info(f"Duplicate exists on disk. Deleting new file: {file_path}")

            try:
                file_path.unlink()
            except Exception as e:
                logging.error(f"Failed to delete duplicate: {e}")
                return

            # Optional: refresh DB metadata
            update_file_record(
                file_id=file_id,
                filename=existing_filename,
                original_path=existing_path,
                new_path=existing_path,
                category=db_category
            )

            return

        # ✅ CASE 2: DB record exists but file missing
        else:
            logging.info(f"DB record exists but file missing. Replacing with new file: {file_path}")
            replacing_existing = True
    else:
        replacing_existing = False

    # -----------------------------
    # 🏷️ Smart rename
    # -----------------------------
    timestamp = get_timestamp()
    clean_name = strip_existing_timestamp(file_path.name)
    base_name = f"{timestamp}_{clean_name}"
    unique_name = get_unique_filename(target_folder, base_name)
    target_path = target_folder / unique_name

    # -----------------------------
    # 🚚 Move file
    # -----------------------------
    try:
        shutil.move(str(file_path), str(target_path))
        logging.info(f"Organized {file_path} → {target_path}")
    except Exception as e:
        logging.error(f"Failed to move {file_path} to {target_path}: {e}")
        return

    # -----------------------------
    # 🆕 SAVE OR UPDATE DATABASE
    # -----------------------------
    try:
        if record and not existing_path.exists():
            # CASE 2 → update existing record
            update_file_record(
                file_id=file_id,
                filename=file_path.name,
                original_path=file_path,
                new_path=target_path,
                category=db_category
            )
        else:
            # New file → insert
            save_file_record(
                filename=target_path.name,
                original_path=str(file_path),
                new_path=str(target_path),
                category=str(db_category),
                file_hash=file_hash,
                extension=target_path.suffix,
                file_size=target_path.stat().st_size
            )

    except Exception as e:
        logging.error(f"DB operation failed for {file_path}: {e}")


def organize_all() -> None:
    """Organize all files in the watch folder."""
    for file_path in WATCH_FOLDER.iterdir():
        if file_path.is_file():
            try:
                if is_file_ready(str(file_path)):
                    organize_file(file_path)
            except Exception as e:
                logging.error(f"Error processing {file_path}: {e}")