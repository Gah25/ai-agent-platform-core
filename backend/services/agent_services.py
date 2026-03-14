from agents.monitoring_agent import MonitoringAgent
from database.models import Agent
from services.result_service import save_agent_result
from database.session import SessionLocal
import json


def create_agent(db, agent_data):

    new_agent = Agent(
        name=agent_data.name,
        instruction=agent_data.instruction,
        schedule=agent_data.schedule,
        sources=agent_data.sources
    )

    db.add(new_agent)
    db.commit()
    db.refresh(new_agent)

    return new_agent


def get_agents(db):
    return db.query(Agent).all()


async def run_agent(db, agent_id):

    agent = db.query(Agent).filter(Agent.id == agent_id).first()

    if not agent:
        return None
    
    monitoring_agent = MonitoringAgent(agent)
    result = await monitoring_agent.run()
    db_result = SessionLocal()

    save_agent_result(
        db_result,
        agent_id,
        json.dumps(result)
    )
    db_result.close()
    return result

def run_agent_job(agent_id):
    print(f"Running scheduled agent {agent_id}")
