from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Dict

class JsonStore:
    def __init__(self, path: Path):
        self.path = path
        self.path.parent.mkdir(parents=True, exist_ok=True)
        if not self.path.exists():
            self._write({})
    
    def _read(self) -> Dict[str, Any]:
        return json.loads(self.path.read_text(encoding="utf-8"))
    
    def _write(self, data: Dict[str, Any]) -> None:
        self.path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    
    def get(self, user_id: str) -> Dict[str, Any]:
        return self._read().get(user_id, {})
    
    def set(self, user_id: str, data: Dict[str, Any]) -> None:
        db = self._read()
        db[user_id] = data
        self._write(db)
    
    def merge(self, user_id: str, patch: Dict[str, Any]) -> Dict[str, Any]:
        def deep_merge(a, b):
            for k, v in b.items():
                if isinstance(v, dict) and isinstance(a.get(k), dict):
                    deep_merge(a[k], v)
                else:
                    a[k] = v
            return a
        
        current = self.get(user_id) or {}
        newv = deep_merge(current, patch)
        self.set(user_id, newv)
        return newv