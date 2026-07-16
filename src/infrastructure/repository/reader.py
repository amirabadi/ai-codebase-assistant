from pathlib import Path

class RepositoryReader:
    _VALID_EXTENSIONS = {".py", ".md", ".txt", ".json", ".csv", ".toml", ".yaml"}

    def _is_valid_file(self, file_path):
        return file_path.suffix in self._VALID_EXTENSIONS

    def _read_file(self, file_path):
        try:
            with open(file_path, "r") as f:
                content = f.read()
                return content
        except Exception as e:
            return None

    def read_content(self, local_path):
        dataset = []
        repo_path = Path(local_path)
        for file_path in repo_path.rglob("*"):
            if file_path.is_file() and self._is_valid_file(file_path):
                content = self._read_file(file_path)
                if content is None:
                    continue
                dataset.append({"path": str(file_path.relative_to(repo_path)),
                                "content": content})
        return dataset
