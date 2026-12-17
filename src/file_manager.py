from pathlib import Path

DATABASE_DIR = Path(__file__).parent / "database"
TREES_FILE_PATH = DATABASE_DIR / "trees.json"
TREE_ID_COUNTER_FILE_PATH = DATABASE_DIR / "id_counter.txt"

def initialize() -> None:
	Path.mkdir(DATABASE_DIR, exist_ok=True)
	Path.touch(TREES_FILE_PATH)
	Path.touch(TREE_ID_COUNTER_FILE_PATH)