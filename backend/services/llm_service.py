import os
import requests

class LLMService:

    def __init__(self):
        self.url = "http://localhost:11434/api/generate"
        self.model = "llama3"
    
    def summarize_news(self, articles):

        text = "\n".join([a["title"] for a in articles])
        prompt = f"""
        Analise os seguintes títulos de notícias:

        {text}

        Retorne o resultado em português do Brasil.

        Formato:

        Resumo:
        (pequena explicação)

        Tópicos principais:
        - tópico 1
        - tópico 2
        - tópico 3
        """

        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False
        }

        response = requests.post(self.url, json=payload)
        data = response.json()
        return data["response"]
