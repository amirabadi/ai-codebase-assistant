class Retrieval:
    def __init__(self,embedding_service,store):
        self.embedding_service = embedding_service
        self.store = store

    def retrieve(self,question,k=5):
        query_embedding = self.embedding_service.get_embedding(question)
        results = self.store.search(query_embedding,k=k)

        return results