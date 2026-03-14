from pydantic import BaseModel

class AgentCreate(BaseModel):
    name: str
    instruction: str
    schedule: str
    sources: str

class AgentResponse(BaseModel):
    id: int
    name: str
    instruction: str
    schedule: str
    sources: str

    class Config:
        from_attributes = True