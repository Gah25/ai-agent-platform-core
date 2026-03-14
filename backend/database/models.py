from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime


Base = declarative_base()


class Agent(Base):

    __tablename__ = "agents"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    instruction = Column(String)
    schedule = Column(String)
    sources = Column(String)

    results = relationship("AgentResult", back_populates="agent")

class AgentResult(Base):
    __tablename__ = "agent_results"

    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("agents.id"))
    result = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    agent = relationship("Agent", back_populates="results")