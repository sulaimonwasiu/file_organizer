import sqlite3
from collections import defaultdict
from datetime import datetime
from pathlib import Path

from file_organizer.config import DB_PATH


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


# -------------------------------
# 📊 CATEGORY DISTRIBUTION
# -------------------------------
def get_category_distribution():
    """
    Returns number of files per category.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, COUNT(*) 
        FROM files 
        GROUP BY category
        ORDER BY COUNT(*) DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return [{"category": row[0], "count": row[1]} for row in results]


def get_file_type_distribution():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT extension, COUNT(*) 
        FROM files
        GROUP BY extension
        ORDER BY COUNT(*) DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return [
        {"extension": row[0] or "unknown", "count": row[1]}
        for row in results
    ]

# -------------------------------
# 📈 ACTIVITY OVER TIME
# -------------------------------
def get_activity_over_time():
    """
    Returns number of files organized per day.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT created_at 
        FROM files
    """)

    rows = cursor.fetchall()
    conn.close()

    activity = defaultdict(int)

    for (timestamp,) in rows:
        try:
            date = datetime.fromisoformat(timestamp).date()
            activity[str(date)] += 1
        except Exception:
            continue

    return [{"date": k, "count": v} for k, v in sorted(activity.items())]


# -------------------------------
# 🔁 DUPLICATE STATS
# -------------------------------
def get_duplicate_stats():
    """
    Returns duplicate statistics based on file_hash.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT file_hash, COUNT(*) as count
        FROM files
        GROUP BY file_hash
        HAVING count > 1
    """)

    duplicates = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM files")
    total_files = cursor.fetchone()[0]

    conn.close()

    duplicate_files = sum([row[1] - 1 for row in duplicates])

    return {
        "total_files": total_files,
        "duplicate_groups": len(duplicates),
        "duplicate_files": duplicate_files,
    }


# -------------------------------
# 📂 FILE TYPE DISTRIBUTION
# -------------------------------
# def get_file_type_distribution():
#     """
#     Returns count of files by extension.
#     """
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#         SELECT extension, COUNT(*) 
#         FROM files
#         GROUP BY extension
#         ORDER BY COUNT(*) DESC
#     """)

#     results = cursor.fetchall()
#     conn.close()

#     return [{"extension": row[0], "count": row[1]} for row in results]


def get_file_type_distribution():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT new_path FROM files
    """)

    rows = cursor.fetchall()
    conn.close()

    counts = {}

    for (path,) in rows:
        ext = Path(path).suffix.lower()
        counts[ext] = counts.get(ext, 0) + 1

    return [{"extension": k, "count": v} for k, v in counts.items()]


# -------------------------------
# 🕒 RECENT ACTIVITY
# -------------------------------
def get_recent_activity(limit: int = 5):
    """
    Returns recently organized files.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT new_path, category, created_at
        FROM files
        ORDER BY created_at DESC
        LIMIT ?
    """, (limit,))

    results = cursor.fetchall()
    conn.close()

    return [
        {
            "file": Path(row[0]).name,
            "category": row[1],
            "timestamp": row[2],
        }
        for row in results
    ]


def search_files(query: str, limit: int = 50):
    """
    Search files by category.
    """
    conn = get_connection()
    cursor = conn.cursor()

    search_pattern = f"%{query.strip().lower()}%"
    cursor.execute(
        """
        SELECT filename, category, new_path, original_path, created_at
        FROM files
        WHERE LOWER(category) LIKE ?
        ORDER BY created_at DESC
        LIMIT ?
        """,
        (search_pattern, limit),
    )

    results = cursor.fetchall()
    conn.close()

    return [
        {
            "filename": row[0],
            "category": row[1],
            "new_path": row[2],
            "original_path": row[3],
            "created_at": row[4],
        }
        for row in results
    ]


def get_file_stats():
    """
    Returns summary statistics for files.
    """
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM files")
    total_files = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT category) FROM files")
    total_categories = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(DISTINCT extension) FROM files")
    total_extensions = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT file_hash, COUNT(*) as count
        FROM files
        GROUP BY file_hash
        HAVING count > 1
        """
    )
    duplicates = cursor.fetchall()
    duplicate_files = sum(row[1] - 1 for row in duplicates)

    conn.close()

    return {
        "total_files": total_files,
        "total_categories": total_categories,
        "total_extensions": total_extensions,
        "duplicate_files": duplicate_files,
        "duplicate_groups": len(duplicates),
    }


# -------------------------------
# 📦 STORAGE USAGE
# -------------------------------
# def get_storage_usage():
#     """
#     Returns storage usage per category.
#     """
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#         SELECT category, SUM(file_size)
#         FROM files
#         GROUP BY category
#     """)

#     results = cursor.fetchall()
#     conn.close()

#     return [
#         {
#             "category": row[0],
#             "size_bytes": row[1] or 0,
#         }
#         for row in results
#     ]

# def get_storage_usage():
#     conn = get_connection()
#     cursor = conn.cursor()

#     cursor.execute("""
#         SELECT category, SUM(file_size)
#         FROM files
#         GROUP BY category
#     """)

#     results = cursor.fetchall()
#     conn.close()

#     return [
#         {
#             "category": row[0],
#             "size_bytes": row[1] if row[1] else 0,
#         }
#         for row in results
#     ]

def get_storage_usage():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(file_size)
        FROM files
        GROUP BY category
        ORDER BY SUM(file_size) DESC
    """)

    results = cursor.fetchall()
    conn.close()

    return [
        {
            "category": row[0],
            "size_bytes": row[1] or 0,
        }
        for row in results
    ]