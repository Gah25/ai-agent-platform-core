from sqlalchemy.orm import Session
from database.models import AgentResult

def save_agent_result(db: Session, agent_id: int, result: str):
    
    record = AgentResult(
        agent_id=agent_id,
        result=result
    )

    db.add(record)
    db.commit()

def get_agent_results(db: Session, agent_id: int):
    return db.query(AgentResult)\
    .filter(AgentResult.agent_id == agent_id)\
    .order_by(AgentResult.created_at.desc())\
    .all()