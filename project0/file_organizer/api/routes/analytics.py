from fastapi import APIRouter

from file_organizer.analytics import (
    get_category_distribution,
    get_activity_over_time,
    get_duplicate_stats,
    get_file_type_distribution,
    get_recent_activity,
    get_storage_usage,
)

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/categories")
def categories():
    return get_category_distribution()


@router.get("/activity")
def activity():
    return get_activity_over_time()


@router.get("/duplicates")
def duplicates():
    return get_duplicate_stats()


@router.get("/file-types")
def file_types():
    return get_file_type_distribution()


@router.get("/recent")
def recent(limit: int = 10):
    return get_recent_activity(limit)


@router.get("/storage")
def storage():
    return get_storage_usage()