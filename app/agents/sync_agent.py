from app.qdrant_client import QdrantManager

class SyncAgent:
    def __init__(self, drive, parser, chunker, embedder):
        self.drive = drive
        self.parser = parser
        self.chunker = chunker
        self.embedder = embedder
        self.qdrant = QdrantManager()

    def sync(self):
        drive_files = self.drive.list_files()
        stored_files = self.qdrant.get_all_file_metadata()

        new_files, modified_files, deleted_files = self.detect_changes(
            drive_files, stored_files
        )

        for f in new_files + modified_files:
            self.process_file(f)

        for file_id in deleted_files:
            self.qdrant.delete_by_file_id(file_id)

    def detect_changes(self, drive_files, stored_files):
        drive_map = {f["id"]: f for f in drive_files}
        stored_map = {f["file_id"]: f for f in stored_files}

        new, modified, deleted = [], [], []

        for fid, f in drive_map.items():
            if fid not in stored_map:
                new.append(f)
            elif f["modifiedTime"] != stored_map[fid]["modifiedTime"]:
                modified.append(f)

        for fid in stored_map:
            if fid not in drive_map:
                deleted.append(fid)

        return new, modified, deleted

    def process_file(self, file):
        content = self.drive.download_file(file["id"])
        text = self.parser.parse(content, file["mimeType"])
        chunks = self.chunker.chunk(text)
        embeddings = self.embedder.embed(chunks)

        points = []
        for i, chunk in enumerate(chunks):
            points.append({
                "id": f"{file['id']}_{i}",
                "vector": embeddings[i],
                "payload": {
                    "file_id": file["id"],
                    "modifiedTime": file["modifiedTime"],
                    "text": chunk
                }
            })

        self.qdrant.upsert(points)