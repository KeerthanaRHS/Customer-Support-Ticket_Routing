from fastapi import FastAPI
from models import Action, StepResponse
from env import OpenEnv

app = FastAPI()
env = OpenEnv()

@app.get("/")
def root():
    return {"status": "running"}

@app.post("/reset")
def reset():
    return env.reset()

@app.post("/step")
def step(action: Action):
    result = env.step(action.dict())
    return result

@app.get("/state")
def state():
    return env.state_fn()