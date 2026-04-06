import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
from models import SentinelAction, SentinelObservation, SentinelState
from sentinel_env_environment import SentinelEnv

app = FastAPI(title="Sentinel Env", description="Cybersecurity Sentinel Environment")
env = SentinelEnv()

# Load HTML template once at startup
_TEMPLATE_PATH = os.path.join(os.path.dirname(__file__), "templates", "index.html")
with open(_TEMPLATE_PATH, "r", encoding="utf-8") as f:
    _HTML = f.read()

class ResetRequest(BaseModel):
    task_id: Optional[str] = "easy-lockdown"

@app.get("/", response_class=HTMLResponse)
def root():
    return _HTML

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/metadata")
def metadata():
    data = env.get_metadata()
    data["current_task"] = env._state.current_task_id
    data["step_count"] = env._state.step_count
    return data

@app.post("/reset")
def reset(request: Optional[ResetRequest] = None):
    task_id = request.task_id if request and request.task_id else "easy-lockdown"
    obs = env.reset(task_id=task_id)
    return {"observation": obs.dict()}

@app.post("/step")
def step(action: SentinelAction):
    obs, reward, done, info = env.step(action)
    return {"observation": obs.dict(), "reward": reward, "done": done, "info": info}

@app.get("/state")
def state():
    return env._state.dict()

def main():
    uvicorn.run("server.app:app", host="0.0.0.0", port=7860)

if __name__ == "__main__":
    main()
