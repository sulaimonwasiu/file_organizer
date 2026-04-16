from fastapi import APIRouter

from file_organizer.analytics import get_recent_activity, search_files, get_file_stats

router = APIRouter(prefix="/files", tags=["Files"])


@router.get("/recent")
def recent_files(limit: int = 5):
    return get_recent_activity(limit)


@router.get("/search")
def search(query: str, limit: int = 50):
    return search_files(query, limit)


@router.get("/stats")
def stats():
    return get_file_stats()
