from typing import Dict

import toml
from pathlib import Path

class TomlReader:
    def __init__(self):
        self.path_file=Path(__file__).resolve().parent/"../../application.toml"
    def read_file(self):
        value_file = toml.load(self.path_file)
        return value_file

# if __name__ == "__main__":
#     t = TomlReader()
#     print(t.read_file())