from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
import uuid
from datetime import datetime
import os
import requests
import json

app = FastAPI(title="HumanValidator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

JOBS_FILE = "jobs.json"

def load_jobs():
    if os.path.exists(JOBS_FILE):
        try:
            with open(JOBS_FILE, "r") as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_jobs(jobs):
    with open(JOBS_FILE, "w") as f:
        json.dump(jobs, f, indent=2)

jobs = load_jobs()

RESEND_API_KEY = os.getenv("RESEND_API_KEY", "")
NOTIFY_EMAIL = "michel.dutilleux@gmail.com"
PAYMENT_ADDRESS = "0xc11c2582a0E466e196f670a33eA796335B4D8Da8"
PAYMENT_CHAIN = "base"

class ValidateRequest(BaseModel):
    media_url: str
    media_type: str = "image"
    prompt: str
    callback_url: Optional[str] = None
    price_usdc: float = 0.20

def send_notification(job_id: str, prompt: str, price: float, media_url: str):
    if not RESEND_API_KEY:
        print("RESEND_API_KEY not set, skipping email")
        return
    try:
        print(f"Sending email via Resend for {job_id}")
        response = requests.post(
            "https://api.resend.com/emails",
            headers={
                "Authorization": f"Bearer {RESEND_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "from": "HumanValidator <onboarding@resend.dev>",
                "to": [NOTIFY_EMAIL],
                "subject": f"Nouvelle validation - {price} USDC",
                "text": f"Nouvelle tâche HumanValidator\n\nID: {job_id}\nPrompt: {prompt}\nPrix: {price} USDC\nMédia: {media_url}\n\nValide ici : https://forkshadow.github.io/human-validator/"
            },
            timeout=10
        )
        if response.status_code == 200:
            print(f"Email sent for {job_id}")
        else:
            print(f"Resend error: {response.status_code} - {response.text}")
    except Exception as e:
        print(f"Email error: {e}")

@app.get("/")
def root():
    return {
        "status": "HumanValidator API",
        "jobs": len(jobs),
        "payment_address": PAYMENT_ADDRESS,
        "payment_chain": PAYMENT_CHAIN,
        "currency": "USDC"
    }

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
        "created_at": datetime.utcnow().isoformat(),
        "payment_address": PAYMENT_ADDRESS,
        "payment_chain": PAYMENT_CHAIN
    }
    save_jobs(jobs)
    send_notification(job_id, req.prompt, req.price_usdc, req.media_url)
    return {
        "job_id": job_id,
        "status": "queued",
        "payment_address": PAYMENT_ADDRESS,
        "payment_chain": PAYMENT_CHAIN,
        "amount_usdc": req.price_usdc
    }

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
    save_jobs(jobs)
    return {"ok": True, "job": jobs[job_id]}
