from uuid import UUID
from core.exceptions import PermanentJobError
from models.job import JobType, JobStatus

def validate_payload(payload: dict):
    if not payload:
        raise PermanentJobError("WORD_STATS_COMPARE requires payload")
    
    left_id = payload.get("left_job_id")
    right_id = payload.get("right_job_id")
    
    if not left_id or not right_id:
        raise PermanentJobError("WORD_STATS_COMPARE requires left_job_id and right_job_id")
    
    try:
        if UUID(str(left_id)) == UUID(str(right_id)):
            raise PermanentJobError("left_job_id and right_job_id must be different")
    except ValueError:
        raise PermanentJobError("left_job_id and right_job_id must be valid UUIDs")

def _validate_source(job, side: str):
    if not job: raise PermanentJobError(f"{side.capitalize()} source job not found")
    if job.type != JobType.WORD_STATS: raise PermanentJobError(f"{side.capitalize()} job is not WORD_STATS")
    if job.status != JobStatus.DONE: raise PermanentJobError(f"{side.capitalize()} job is not DONE")
    if not isinstance(job.result, dict) or "top_words" not in job.result:
        raise PermanentJobError(f"{side.capitalize()} job result is invalid")

async def handler(job, job_repo):
    validate_payload(job.payload)
    
    left = await job_repo.get_by_id(job.payload["left_job_id"])
    right = await job_repo.get_by_id(job.payload["right_job_id"])
    
    _validate_source(left, "left")
    _validate_source(right, "right")
    
    l_set = set(left.result["top_words"].keys())
    r_set = set(right.result["top_words"].keys())
    
    return {
        "left_job_id": str(left.id),
        "right_job_id": str(right.id),
        "left_url": left.payload.get("url"),
        "right_url": right.payload.get("url"),
        "common_words": sorted(list(l_set & r_set)),
        "left_only": sorted(list(l_set - r_set)),
        "right_only": sorted(list(r_set - l_set))
    }