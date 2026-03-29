from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class Incident(BaseModel):
    id: str
    description: str
    priority: Optional[str] = None
    assigned_team: Optional[str] = None
    status: str = "Open"

class Observation(BaseModel):
    incidents: List[Incident]
    knowledge_base: Dict[str, str]
    available_teams: List[str]
    step_count: int

class Action(BaseModel):
    command: str  # ACKNOWLEDGE, PRIORITIZE, ROUTE, RESOLVE
    incident_id: str
    value: Optional[str] = None

class StepResponse(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: Dict[str, Any]