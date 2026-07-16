from src.infrastructure.repository.reader import RepositoryReader
from src.infrastructure.chunk.content_chunk import Chunker
from src.infrastructure.ollama.embedding import OllamaEmbedding
from src.infrastructure.chromadb.store import ChromaDbStore
from src.infrastructure.toml.reader import TomlReader


class DatasetService:
    def __init__(self):
        self.reader = RepositoryReader()
        self.chunker = Chunker()
        self.embedding = OllamaEmbedding()
        self.store= ChromaDbStore()
        toml_file_reading = TomlReader()
        app_config = toml_file_reading.read_file()
        self.repo_path = app_config["repo_path"]

    def build_dataset(self):
        data_list = self.reader.read_content(self.repo_path.get('path'))
        all_chunk =self.chunker.chunker(data_list)
        for item in all_chunk:
            embedding = self.embedding.get_embedding(item.content)

            self.store.add(item, embedding)










