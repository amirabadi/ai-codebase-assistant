from src.model.chunk import Chunk
class Chunker:
    def _chunk_file(self,content,chunk_size):
        for i in range(0,len(content),chunk_size):
            yield {
            "start": i,
            "end": i + chunk_size,
            "content": content[i:i+chunk_size]
        }
    def chunker(self,list_content,chunk_size=200):
        chunk_all =[]
        for data in list_content:
            for idx, chunk in enumerate(self._chunk_file(data["content"], chunk_size)):

                chunk_all.append(Chunk(path=data["path"],
                    chunk_id= idx,
                    start=chunk["start"],
                    end=chunk["end"],
                    content=chunk["content"]))

        return chunk_all