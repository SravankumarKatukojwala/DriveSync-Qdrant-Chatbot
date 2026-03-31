from app.agents.drive_agent import DriveAgent
from app.agents.parser_agent import ParserAgent
from app.agents.chunking_agent import ChunkingAgent
from app.agents.embedding_agent import EmbeddingAgent
from app.agents.sync_agent import SyncAgent

def run_sync():
    sync = SyncAgent(
        DriveAgent(),
        ParserAgent(),
        ChunkingAgent(),
        EmbeddingAgent()
    )
    sync.sync()