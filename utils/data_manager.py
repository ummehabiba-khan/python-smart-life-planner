import json
from pathlib import Path

class DataManager:
    def __init__(self, base_dir):
        self.base_dir = Path(base_dir)

    def load_json(self, relative_path, default):
        path = self.base_dir / relative_path
        if not path.exists() or path.stat().st_size == 0:
            return default
        try:
            with path.open(encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return default

    def save_json(self, relative_path, data):
        path = self.base_dir / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_suffix(path.suffix + ".tmp")
        with temp.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        temp.replace(path)
