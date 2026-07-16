import ollama


class OllamaEmbedding:
    def get_embedding(self, content):
        response = ollama.embed(model="nomic-embed-text",
                                input=content)
        return response["embeddings"][0]