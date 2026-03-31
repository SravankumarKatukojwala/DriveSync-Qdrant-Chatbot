def route_query(query):
    if "youtube" in query.lower():
        return "youtube"
    elif "weather" in query.lower():
        return "web"
    return "rag"