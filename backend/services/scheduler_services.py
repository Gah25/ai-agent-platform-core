from apscheduler.schedulers.background import BackgroundScheduler
from services.agent_services import run_agent_job

scheduler = BackgroundScheduler()

def start_scheduler():
    scheduler.start()

def schedule_agent(agent_id, minutes):
    scheduler.add_job(
        run_agent_job,
        "interval",
        minutes=minutes,
        args=[agent_id]
    )