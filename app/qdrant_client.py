from qdrant_client import QdrantClient
from app.config import *

class QdrantManager:
    def __init__(self):
        self.client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
        self.collection_name = COLLECTION_NAME

    def upsert(self, points):
        self.client.upsert(
            collection_name=self.collection_name,
            points=points
        )

    def search(self, vector):
        return self.client.search(
            collection_name=self.collection_name,
            query_vector=vector,
            limit=5
        )

    def delete_by_file_id(self, file_id):
        self.client.delete(
            collection_name=self.collection_name,
            points_selector={
                "filter": {
                    "must": [
                        {"key": "file_id", "match": {"value": file_id}}
                    ]
                }
            }
        )

    def get_all_file_metadata(self):
        records = self.client.scroll(
            collection_name=self.collection_name,
            limit=10000,
            with_payload=True
        )[0]

        seen = {}
        for r in records:
            p = r.payload
            fid = p.get("file_id")

            if fid and fid not in seen:
                seen[fid] = {
                    "file_id": fid,
                    "modifiedTime": p.get("modifiedTime")
                }

        return list(seen.values())