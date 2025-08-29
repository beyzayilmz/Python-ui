from __future__ import annotations
from typing import Any, Dict, List, Optional
from .health import HealthContextBuilder

class DietContextBuilder(HealthContextBuilder):
    def __init__(self):
        super().__init__()
        self.context["diet_profile"] = {}
        self.context["goals"] = {}
        self.context["lifestyle"] = {}

    def add_diet_behavior(
        self, meals_per_day: int, meal_times: List[str],
        water_intake: str, disliked_foods: List[str],
        preferred_foods: List[str], eating_out_freq: Optional[float], snacks_per_day: Optional[float],
    ) -> "DietContextBuilder":
        self.context["diet_profile"].update({
            "meals_per_day": meals_per_day,
            "meal_times": meal_times,
            "water_intake": water_intake,
            "disliked_foods": disliked_foods,
            "preferred_foods": preferred_foods,
            "eating_out_freq": eating_out_freq,
            "snacks_per_day": snacks_per_day,
        })
        return self

    def add_goals(self, primary_goal: str, target_weight: Optional[float] = None,
                  secondary_goals: Optional[List[str]] = None) -> "DietContextBuilder":
        self.context["goals"].update({
            "primary_goal": primary_goal,
            "target_weight": target_weight,
            "secondary_goals": secondary_goals or [],
        })
        return self

    def add_lifestyle(
        self, workout_freq: str, daily_steps: int,
        activity_level: str, sleep_hours: float,
        stress_level: int, work_schedule: str,
    ) -> "DietContextBuilder":
        self.context["lifestyle"].update({
            "workout_freq": workout_freq,
            "daily_steps": daily_steps,
            "activity_level": activity_level,
            "sleep": f"{sleep_hours} saat",
            "stress_level": f"{stress_level}/10",
            "work_schedule": work_schedule,
        })
        return self

    def _macro_targets(self, kcal: float, weight: float, primary_goal: str) -> Dict[str, float]:
        pg = (primary_goal or "").lower()
        if "muscle" in pg:
            p_g_perkg, fat_ratio = 1.6, 0.25
        elif "weight" in pg:
            p_g_perkg, fat_ratio = 1.2, 0.3
        else:
            p_g_perkg, fat_ratio = 1.0, 0.4

        protein_g = round(p_g_perkg * weight, 0)
        protein_kcal = protein_g * 4
        fat_kcal = kcal * fat_ratio
        fat_g = round(fat_kcal / 9, 0)
        carbs_kcal = max(kcal - (protein_kcal + fat_kcal), 0)
        carbs_g = round(carbs_kcal / 4, 0)
        return {"kcal": round(kcal), "protein_g": protein_g, "fat_g": fat_g, "carbs_g": carbs_g}

    def build(self) -> Dict[str, Any]:
        self._set_created()
        u = self.context.get("user_data", {})
        l = self.context.get("lifestyle", {})
        g = self.context.get("goals", {})

        bmr = self._mifflin_st_jeor(u.get("gender"), u.get("weight"), u.get("height"), u.get("age"))
        if bmr:
            tdee = bmr * self._activity_multiplier(l.get("activity_level"))
            primary = (g.get("primary_goal") or "").lower()

        self.context["computed"]["safety_flags"] = self._safety_flags()
        return self.context