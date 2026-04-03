import json
from pathlib import Path
from threading import Lock


class JsonFavouritesStore:
    def __init__(self, file_path: Path):
        self._file_path = file_path
        self._lock = Lock()

    def _ensure_file(self) -> None:
        self._file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self._file_path.exists():
            self._file_path.write_text(json.dumps({"favourites": []}, indent=2), encoding="utf-8")

    def get_all(self) -> list[str]:
        with self._lock:
            self._ensure_file()
            data = json.loads(self._file_path.read_text(encoding="utf-8") or "{}")
            favs = data.get("favourites", [])
            if not isinstance(favs, list):
                return []
            # keep only strings
            return [c for c in favs if isinstance(c, str)]

    def add(self, city: str) -> list[str]:
        city = city.strip()
        with self._lock:
            current = self.get_all()
            if city not in current:
                current.append(city)
            self._file_path.write_text(json.dumps({"favourites": current}, indent=2), encoding="utf-8")
            return current

    def remove(self, city: str) -> tuple[bool, list[str]]:
        city = city.strip()
        with self._lock:
            current = self.get_all()
            if city in current:
                current = [c for c in current if c != city]
                self._file_path.write_text(json.dumps({"favourites": current}, indent=2), encoding="utf-8")
                return True, current
            return False, current

