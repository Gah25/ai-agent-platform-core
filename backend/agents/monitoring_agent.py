from agents.base_agent import BaseAgent
from services.rss_service import fetch_rss_feed
from services.llm_service import LLMService

class MonitoringAgent(BaseAgent):

    async def run(self):
        print(f"Running monitoring agent {self.config.id}")

        sources = self.config.sources

        articles = fetch_rss_feed(sources)

        llm = LLMService()

        summary = llm.summarize_news(articles)
        
        result = {
            "total_articles": len(articles),
            "articles": articles,
            "summary": summary,
            "message": "Monitoring executed",
            "sources": sources
        }

        return result