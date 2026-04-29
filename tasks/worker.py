import asyncio
from tasks.celery_app import celery_app
from core.db import AsyncSessionLocal
from repositories.job_repo import JobRepository
from tasks.executor import execute_job

@celery_app.task(name="run_job")
def run_job(job_id: str):
    async def run():
        async with AsyncSessionLocal() as session:
            repo = JobRepository(session)
            await execute_job(job_id, repo)
    
    asyncio.run(run())