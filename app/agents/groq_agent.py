import requests
from app.config import GROQ_API_KEY

class GroqAgent:
    def generate(self, query, context):
        url = "https://api.groq.com/openai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}"
        }

        data = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "system", "content": "Answer using context"},
                {"role": "user", "content": f"{query}\n\n{context}"}
            ]
        }

        res = requests.post(url, headers=headers, json=data)
        return res.json()["choices"][0]["message"]["content"]