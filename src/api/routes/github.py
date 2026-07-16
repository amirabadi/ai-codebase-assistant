from fastapi import APIRouter
from functools import lru_cache

from src.application.services.github_service import GitHubService
from src.infrastructure.github.client import GitHubClient

router = APIRouter()
service = GitHubService(GitHubClient())

@router.get("/download")
async def fetch(repo_url):
    content = service.download_repo(repo_url)
    return {"content": content}