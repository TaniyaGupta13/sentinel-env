import uuid
from typing import List, Dict, Any
from pydantic import BaseModel, Field
from openenv.core.env_server.types import State


class CloudResource(BaseModel):
    id: str
    type: str
    status: str
    meta: Dict[str, Any] = {}


class SentinelAction(BaseModel):
    command: str
    target_id: str


class SentinelObservation(BaseModel):
    inventory: List[CloudResource]
    security_logs: List[str]
    terminal_output: str


class SentinelState(State):
    episode_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    step_count: int = 0
    current_task_id: str = "easy-lockdown"