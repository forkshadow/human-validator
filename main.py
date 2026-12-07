from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime
import os
import smtplib
from email.mime.text import MIMEText

app = FastAPI(title="HumanValidator API")

jobs = {}

# Email config (set these as environment variables on Railway)
SMTP_SERVER = os.getenv("SMTP_SERVER", "smtp.gmail.com")
SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
SMTP_USER = os.getenv("SMTP_USER", "")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
NOTIFY_EMAIL = "cr.prod59@gmail.com"

class ValidateRequest(BaseModel):
    media_url: str
    media_type: str = "image"
    prompt: str
    callback_url: Optional[str] = None
    price_usdc: float = 0.20

def send_notification(job_id: str, prompt: str, price: float, media_url: str):
    if not SMTP_USER or not SMTP_PASSWORD:
        print("Email not configured, skipping notification")
        return
    try:
        msg = MIMEText(f"Nouvelle tâche HumanValidator\n\nID: {job_id}\nPrompt: {prompt}\nPrix: {price} USDC\nMédia: {media_url}\n\nValide ici : https://forkshadow.github.io/human-validator/")
        msg["Subject"] = f"Nouvelle validation - {price} USDC"
        msg["From"] = SMTP_USER
        msg["To"] = NOTIFY_EMAIL

        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USER, SMTP_PASSWORD)
            server.send_message(msg)
        print(f"Email sent for {job_id}")
    except Exception as e:
        print(f"Email error: {e}")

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
    send_notification(job_id, req.prompt, req.price_usdc, req.media_url)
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
