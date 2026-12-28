import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

def get_data_dir() -> Path:
    return Path(os.getenv("PLRECRUIT_DATA_DIR", REPO_ROOT / "data"))

if __name__ == "__main__":
    print(get_data_dir())