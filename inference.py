import os
import requests

BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")

print("[START]")

# reset
r = requests.post(f"{BASE_URL}/reset")
state = r.json()

ticket = state["ticket"]

# simple logic agent
if "refund" in ticket:
    action = "billing"
elif "crash" in ticket:
    action = "technical"
else:
    action = "general"

print("[STEP]")
print(f"Ticket: {ticket}")
print(f"Action: {action}")

# step
r = requests.post(f"{BASE_URL}/step", json={"category": action})
result = r.json()

print(f"Reward: {result['reward']}")

print("[END]")