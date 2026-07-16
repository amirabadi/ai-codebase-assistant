from src.infrastructure.toml.reader import TomlReader


def test_read_toml_file():
    file_read= TomlReader()
    tt = file_read.read_file()
    print(tt)

if __name__ == "__main__":
    test_read_toml_file()