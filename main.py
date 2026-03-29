from fastapi import FastAPI, HTTPException
from models import Observation, Action, Incident, StepResponse
import uvicorn

app = FastAPI()

class TriageEnvironment:
    def __init__(self):
        self.reset("easy")

    def reset(self, task_id: str):
        self.task_id = task_id
        self.step_count = 0
        self.done = False
        self.kb = {
            "500_error": "Route to Backend, Priority P1",
            "latency": "Route to DevOps, Priority P2",
            "outage": "Route to DevOps, Priority P0"
        }
        self.teams = ["Backend", "DevOps", "Frontend"]
        
        if task_id == "easy":
            self.incidents = [Incident(id="INC-01", description="User login 500 error")]
        elif task_id == "medium":
            self.incidents = [
                Incident(id="INC-02", description="High DB latency"),
                Incident(id="INC-03", description="Button color is wrong")
            ]
        else: # hard
            self.incidents = [Incident(id="INC-04", description="CRITICAL: Payment Gateway Down")]
        
        return self.get_observation()

    def get_observation(self):
        return Observation(
            incidents=self.incidents,
            knowledge_base=self.kb,
            available_teams=self.teams,
            step_count=self.step_count
        )

env = TriageEnvironment()

@app.post("/reset", response_model=Observation)
def reset_endpoint(task_id: str = "easy"):
    return env.reset(task_id)

@app.get("/state", response_model=Observation)
def state_endpoint():
    return env.get_observation()

@app.post("/step", response_model=StepResponse)
def step_endpoint(action: Action):
    env.step_count += 1
    reward = 0.0
    
    # Reward Logic & Grader Integration
    target = next((i for i in env.incidents if i.id == action.incident_id), None)
    if not target:
        return StepResponse(observation=env.get_observation(), reward=-0.1, done=False, info={"error": "Invalid ID"})

    if action.command == "PRIORITIZE":
        target.priority = action.value
        reward += 0.2
    elif action.command == "ROUTE":
        target.assigned_team = action.value
        reward += 0.3
    elif action.command == "RESOLVE":
        if target.priority and target.assigned_team:
            target.status = "Resolved"
            reward += 0.5
            if all(i.status == "Resolved" for i in env.incidents):
                env.done = True

    return StepResponse(observation=env.get_observation(), reward=reward, done=env.done, info={})

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=7860)