from dataclasses import dataclass

@dataclass
class Chunk:
    path: str
    chunk_id: int
    start:int
    end:int
    content: str