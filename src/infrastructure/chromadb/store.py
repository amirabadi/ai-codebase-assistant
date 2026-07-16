import chromadb

from src.infrastructure.toml.reader import TomlReader


class ChromaDbStore:
    def __init__(self):
        toml_file_reading = TomlReader()
        app_config = toml_file_reading.read_file()
        persist_dir = app_config["repo_path"]
        self.client = chromadb.PersistentClient(path=persist_dir.get('path'))
        self.collection = self.client.get_or_create_collection("repository")

    def add(self, item, embedding: list[float]):
        self.collection.add(ids=f"{item.path}_{item.chunk_id}",
            documents=item.content,
            embeddings=[embedding],
            metadatas={  "file_path": item.path, "start":item.start,"end":item.end})

    def search(self, query_embedding,k=5):
        return self.collection.query(
            query_embeddings=query_embedding,
            n_results=k
        )
