from __future__ import annotations
from typing import Any, Dict, List, Tuple
from .base import BaseContextBuilder

class HealthContextBuilder(BaseContextBuilder):
    def __init__(self):
        super().__init__()
        self.context["health_status"] = {}

    def add_health_info(
            self, allergies: List[str], chronic_diseases: List[str],
            food_intolerances: List[str], medications: List[Tuple[str, str, str]],
            past_surgeries: List[str], family_history: List[str],
    ) -> "HealthContextBuilder":
        self.context["health_status"].update({
            "allergies": [x.lower() for x in allergies],
            "chronic_diseases": [x.lower() for x in chronic_diseases],
            "food_intolerances": [x.lower() for x in food_intolerances],
            "medications": [{"name": m[0], "dose": m[1], "freq": m[2]} for m in medications],
            "past_surgeries": [x.lower() for x in past_surgeries],
            "family_history": [x.lower() for x in family_history],
        })
        return self
    
    def _safety_flags(self) -> List[str]:
        flags: List[str] = []
        health = self.context.get("health_status", {})
        diseases = set(health.get("chronic_diseases", []))
        intolerances = set(health.get("food_intolerances", []))
        if "hipertansiyon" in diseases or "hypertension" in diseases:
            flags.append("sodium_limit")
        if "laktoz" in intolerances or "lactose" in intolerances:
            flags.append("lactose_free")
        if health.get("allergies"):
            flags.append("allergen_screen")
        return flags