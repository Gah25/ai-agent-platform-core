from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from api.schemas import AgentCreate, AgentResponse
from database.deps import get_db
from services.agent_services import create_agent
from services.agent_services import get_agents
from services.agent_services import run_agent
from services.result_service import get_agent_results

router = APIRouter()

@router.post("/agents", response_model=AgentResponse)
def create_new_agent(agent: AgentCreate, db: Session = Depends(get_db)):

    new_agent = create_agent(db, agent)

    return new_agent

@router.post("/agents/{agent_id}/run")
async def execute_agent(agent_id: int, db: Session = Depends(get_db)):
    
    result = await run_agent(db, agent_id)

    if not result:
        return {"error": "Agent not found"}
    return result

@router.get("/agents", response_model=list[AgentResponse])
def list_agents(db: Session = Depends(get_db)):

    agents = get_agents(db)
    
    return agents

@router.get("/{agent_id}/results")
def agent_results(agent_id: int, db: Session = Depends(get_db)):
    return get_agent_results(db, agent_id)
