import asyncio
from fastapi import FastAPI
from api.routes_agents import router as agents_router
from scheduler.agent_scheduler import scheduler_loop

app = FastAPI()

app.include_router(agents_router, prefix="/agents", tags=["Agents"])

@app.get("/")
def root():
    return {"message": "AI Agent Platform API is running"}

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(scheduler_loop())