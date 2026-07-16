from fastapi import FastAPI

from src.api.routes import github
from src.api.routes import dataset
from src.api.routes import chat

app = FastAPI()
app.include_router(github.router, prefix="/github")

app.include_router(dataset.router, prefix="/dataset")

app.include_router(chat.router, prefix="/chat")

