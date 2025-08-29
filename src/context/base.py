from __future__ import annotations
from typing import Any, Dict, List, Optional
from datetime import datetime

class BaseContextBuilder:
    def __init__(self):
        self.context: Dict[str, Any] = {
            "metadata": {"version": "1.2", "created_at": None},
            "user_data": {},
            "computed": {},
        }

    def add_personal_info(
            self, age:int, height:float, weight:float,
            religion_restrictions: Optional[List[str]] = None,
            body_composition: Optional[Dict[str, float]] = None,
            gender : Optional[str] = None,
            occupation: Optional[str] = None,
    ) -> "BaseContextBuilder":
        self.context["user_data"].update({
            "age": age,
            "height": height,
            "weight": weight,
            "gender": gender,
            "occupation": occupation,
            "bmi": round(weight / ((height / 100) ** 2), 1) if height else None,
            "religion_restrictions": religion_restrictions or [],
            "body_composition": body_composition or {},
        })
        return self
    
    ACTIVITY_MAP = {
        "sedentary": 1.2, "düşük": 1.2, "dusuk": 1.2, "low": 1.2, "az": 1.2,
        "light": 1.375, "hafif": 1.375,
        "moderate": 1.55, "orta": 1.55,
        "high": 1.725, "yüksek": 1.725, "yuksek": 1.725,
        "very_high": 1.9, "very active": 1.9, "çok yüksek": 1.9, "cok yuksek": 1.9
    }
    
    @staticmethod
    def _activity_multiplier(level: Optional[str]) -> float:
        lvl = (level or "").strip().lower().replace(" ", "_")
        return BaseContextBuilder.ACTIVITY_MAP.get(lvl, 1.375)

    @staticmethod
    def _mifflin_st_jeor(gender: Optional[str], weight: float, height_cm: float, age: int) -> Optional[float]:
        if not gender or not weight or not height_cm or not age:
            return None
        g = gender.strip().lower()
        if g in {"kadın", "kadin", "k", "female", "f"}:
            return 10*weight + 6.25*height_cm - 5*age - 161
        if g in {"erkek", "e", "male", "m"}:
            return 10*weight + 6.25*height_cm - 5*age + 5
        return None

    def _safety_flags(self) -> List[str]:
        return []

    def _set_created(self) -> None:
        self.context["metadata"]["created_at"] = datetime.now().isoformat()