from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from core.db import get_db
from repositories.job_repo import JobRepository
from models.job import JobType
from tasks.worker import run_job

router = APIRouter(prefix="/jobs", tags=["Jobs"])

@router.post("/")
async def create_job(job_type: JobType, payload: dict = None, db: AsyncSession = Depends(get_db)):
    repo = JobRepository(db)
    job = await repo.create(job_type, payload)
    run_job.delay(str(job.id))
    return {"job_id": job.id}

@router.get("/{job_id}")
async def get_job(job_id: str, db: AsyncSession = Depends(get_db)):
    repo = JobRepository(db)
    job = await repo.get_by_id(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job