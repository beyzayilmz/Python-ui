from __future__ import annotations
from typing import Any, Dict, List
from ..storage.json_store import JsonStore
from ..context.diet import DietContextBuilder

class DietService:
    def __init__(self, storage_path: str):
        self.store = JsonStore(storage_path)

    def get_user_diet(self, user_id: str) -> Dict[str, Any]:
        return self.store.get(user_id)

    def save_user_diet(self, user_id: str, diet_data: Dict[str, Any]) -> None:
        self.store.set(user_id, diet_data)

    def update_user_diet(self, user_id: str, diet_data: Dict[str, Any]) -> Dict[str, Any]:
        return self.store.merge(user_id, diet_data)

    def create_diet_context(self, user_info: Dict[str, Any]) -> DietContextBuilder:
        builder = DietContextBuilder()
        return builder.add_personal_info(
            age=user_info.get("age"),
            height=user_info.get("height"),
            weight=user_info.get("weight"),
            gender=user_info.get("gender"),
            religion_restrictions=user_info.get("religion_restrictions"),
            body_composition=user_info.get("body_composition")
        )