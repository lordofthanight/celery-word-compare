from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from models.job import Job, JobStatus

class JobRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, job_type, payload=None):
        job = Job(type=job_type, payload=payload)
        self.session.add(job)
        await self.session.commit()
        await self.session.refresh(job)
        return job

    async def get_by_id(self, job_id):
        result = await self.session.execute(select(Job).where(Job.id == job_id))
        return result.scalar_one_or_none()

    async def update_status(self, job_id, status: JobStatus, result=None, error=None):
        query = update(Job).where(Job.id == job_id).values(status=status)
        if result is not None: query = query.values(result=result)
        if error is not None: query = query.values(error_message=error)
        await self.session.execute(query)
        await self.session.commit()