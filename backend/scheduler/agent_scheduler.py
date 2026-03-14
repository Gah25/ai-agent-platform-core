import asyncio
from sqlalchemy.orm import Session
from database.session import SessionLocal
from database.models import Agent
from services.agent_services import run_agent

async def scheduler_loop():
    while True:

        db: Session = SessionLocal()
        agents = db.query(Agent).all()
        for agent in agents:
            print(f"[SCHEDULER] Running scheduler agent {agent.id} - {agent.name}")
            try:
                await run_agent(db, agent.id)
            except Exception as e:
                print(f"[SCHEDULER ERROR] {e}")
        
        db.close()
        await asyncio.sleep(60)