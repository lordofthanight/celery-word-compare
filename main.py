from fastapi import FastAPI
from routes import jobs

app = FastAPI(title="Celery Workshop API")
app.include_router(jobs.router)

@app.get("/")
def read_root():
    return {"status": "ok"}