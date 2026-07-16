import os
from git import Repo


class GitHubClient:

    @staticmethod
    def download_repo(repo_url, local_path):
        if not os.path.exists(local_path):
            print("Cloning ...")
            Repo.clone_from(repo_url,local_path)
        else:
            print("File exists")