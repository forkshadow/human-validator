from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime

app = FastAPI(title="HumanValidator API")

jobs = {}

class ValidateRequest(BaseModel):
    media_url: str
    media_type: str = "image"
    prompt: str
    callback_url: Optional[str] = None
    price_usdc: float = 0.20

@app.get("/")
def root():
    return {"status": "HumanValidator API", "jobs": len(jobs)}

@app.post("/v1/validate")
def create_job(req: ValidateRequest):
    job_id = f"job_{uuid.uuid4().hex[:8]}"
    jobs[job_id] = {
        "job_id": job_id,
        "status": "queued",
        "media_url": req.media_url,
        "media_type": req.media_type,
        "prompt": req.prompt,
        "price_usdc": req.price_usdc,
        "approved": None,
        "comment": None,
        "created_at": datetime.utcnow().isoformat()
    }
    return {"job_id": job_id, "status": "queued"}

@app.get("/v1/jobs/{job_id}")
def get_job(job_id: str):
    if job_id not in jobs:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs[job_id]

@app.get("/v1/jobs")
def list_jobs():
    return list(jobs.values())

@app.post("/internal/decide/{job_id}")
def decide(job_id: str, approved: bool, comment: str = ""):
    if job_id not in jobs:
        raise HTTPException(status_code=404)
    jobs[job_id]["status"] = "completed"
    jobs[job_id]["approved"] = approved
    jobs[job_id]["comment"] = comment
    jobs[job_id]["completed_at"] = datetime.utcnow().isoformat()
    return {"ok": True, "job": jobs[job_id]}
