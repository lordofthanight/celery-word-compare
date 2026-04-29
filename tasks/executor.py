from core.exceptions import PermanentJobError
from models.job import JobStatus, JobType
from tasks.handlers import word_stats, word_stats_compare

HANDLERS = {
    JobType.WORD_STATS: word_stats.handler,
    JobType.WORD_STATS_COMPARE: word_stats_compare.handler,
}

async def execute_job(job_id, job_repo):
    job = await job_repo.get_by_id(job_id)
    if not job: return

    handler = HANDLERS.get(job.type)
    try:
        await job_repo.update_status(job_id, JobStatus.PENDING)
        result = await handler(job, job_repo)
        await job_repo.update_status(job_id, JobStatus.DONE, result=result)
    except PermanentJobError as e:
        await job_repo.update_status(job_id, JobStatus.ERROR, error=e.message)
    except Exception as e:
        await job_repo.update_status(job_id, JobStatus.ERROR, error=str(e))