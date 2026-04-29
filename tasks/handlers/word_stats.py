async def handler(job, job_repo):
    url = job.payload.get("url")
    # Логика анализа текста...
    return {"top_words": {"python": 10, "celery": 5}, "url": url}