""" Este arquivo irá me permitir criar novos agentes depois como:
    - pdf_agent
    - market_agent
    - automation_agent
"""
class BaseAgent:
    
    def __init__(self, agent_config):
        self.config = agent_config
    
    async def run(self):
        raise NotImplementedError("Agent must implement run method")
    

