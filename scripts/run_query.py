from app.agents.query_agent import QueryAgent

def run_query():
    agent = QueryAgent()

    while True:
        q = input("\nAsk: ")
        print(agent.query(q))