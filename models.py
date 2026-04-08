from pydantic import BaseModel
from typing import Optional

class Action(BaseModel):
    category: str  # billing / technical / general

class State(BaseModel):
    ticket: str
    step: int

class StepResponse(BaseModel):
    state: State
    reward: float
    done: bool
    info: Optional[dict] = None