from src.infrastructure.toml.reader import TomlReader


class GitHubService:
    def __init__(self,client):
        self.client = client
        toml_file_reading = TomlReader()
        app_config = toml_file_reading.read_file()
        self.repo_path = app_config["repo_path"]

    def download_repo(self,repo_url):
        content = self.client.download_repo(repo_url,self.repo_path.get('path'))
        if not content:
            return "File not found"
        return content

