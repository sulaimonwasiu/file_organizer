import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path.home() / ".file_organizer.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS files (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        filename TEXT,
        original_path TEXT,
        new_path TEXT,
        category TEXT,
        file_hash TEXT UNIQUE,
        created_at TIMESTAMP,
        extension TEXT,
        file_size INTEGER
    )
    """)

    conn.commit()
    conn.close()


def file_exists(file_hash):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM files WHERE file_hash = ?", (file_hash,))
    result = cursor.fetchone()

    conn.close()
    return result is not None


# def insert_file(filename, original_path, new_path, category, file_hash):
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#     INSERT OR IGNORE INTO files 
#     (filename, original_path, new_path, category, file_hash, created_at)
#     VALUES (?, ?, ?, ?, ?, ?)
#     """, (
#         filename,
#         str(original_path),
#         str(new_path),
#         category,
#         file_hash,
#         datetime.now()
#     ))

#     conn.commit()
#     conn.close()

def save_file_record(
    filename,
    original_path,
    new_path,
    category,
    file_hash,
    extension=None,
    file_size=None
):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO files (
            filename, original_path, new_path, category, file_hash, created_at, extension, file_size
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        filename,
        original_path,
        new_path,
        category,
        file_hash,
        datetime.now().isoformat(),
        extension,
        file_size
    ))

    conn.commit()
    conn.close()


def get_file_by_hash(file_hash):
    from file_organizer.database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id, filename, new_path FROM files WHERE file_hash = ?",
        (file_hash,)
    )

    result = cursor.fetchone()
    conn.close()

    return result


def update_file_record(file_id, filename, original_path, new_path, category):
    from file_organizer.database import get_connection

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE files
        SET filename = ?, original_path = ?, new_path = ?, category = ?
        WHERE id = ?
    """, (filename, str(original_path), str(new_path), category, file_id))

    conn.commit()
    conn.close()