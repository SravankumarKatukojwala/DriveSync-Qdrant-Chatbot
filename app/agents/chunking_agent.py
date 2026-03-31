class ChunkingAgent:
    def chunk(self, text, size=500):
        return [text[i:i+size] for i in range(0, len(text), size)]