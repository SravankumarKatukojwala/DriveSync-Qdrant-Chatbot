from app.qdrant_client import QdrantManager
from app.agents.embedding_agent import EmbeddingAgent
from app.agents.groq_agent import GroqAgent

class QueryAgent:
    def __init__(self):
        self.qdrant = QdrantManager()
        self.embedder = EmbeddingAgent()
        self.llm = GroqAgent()

    def query(self, question):
        vector = self.embedder.embed([question])[0]
        results = self.qdrant.search(vector)

        if not results:
            return self.llm.generate(question, "No relevant context found")

        context = "\n".join([r.payload["text"] for r in results])
        return self.llm.generate(question, context)