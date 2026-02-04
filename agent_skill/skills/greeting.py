"""
Greeting Skill - A simple example skill for generating greetings.
"""

from typing import Any, Dict, List
from ..skill import Skill, SkillResult


class GreetingSkill(Skill):
    """
    A skill that generates personalized greetings.

    Example:
        skill = GreetingSkill()
        result = skill.execute({"name": "Alice", "style": "formal"})
        print(result.data)  # "Good day, Alice. It is a pleasure to meet you."
    """

    @property
    def name(self) -> str:
        return "greeting"

    @property
    def description(self) -> str:
        return "Generates personalized greetings in various styles"

    @property
    def tags(self) -> List[str]:
        return ["communication", "utility", "text"]

    @property
    def optional_params(self) -> List[str]:
        return ["name", "style"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        name = context.get("name", "World")
        style = context.get("style", "casual")

        greetings = {
            "casual": f"Hey {name}! How's it going?",
            "formal": f"Good day, {name}. It is a pleasure to meet you.",
            "friendly": f"Hello there, {name}! Great to see you!",
            "professional": f"Hello {name}, thank you for reaching out.",
        }

        greeting = greetings.get(style, greetings["casual"])

        return SkillResult.success(
            data=greeting,
            message=f"Generated {style} greeting for {name}"
        )
