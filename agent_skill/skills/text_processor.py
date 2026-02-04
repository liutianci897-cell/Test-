"""
Text Processor Skill - A skill for text manipulation operations.
"""

from typing import Any, Dict, List
from ..skill import Skill, SkillResult


class TextProcessorSkill(Skill):
    """
    A skill that performs various text processing operations.

    Example:
        skill = TextProcessorSkill()
        result = skill.execute({
            "text": "hello world",
            "operation": "uppercase"
        })
        print(result.data)  # "HELLO WORLD"
    """

    @property
    def name(self) -> str:
        return "text_processor"

    @property
    def description(self) -> str:
        return "Performs text processing operations (uppercase, lowercase, reverse, count, etc.)"

    @property
    def tags(self) -> List[str]:
        return ["text", "utility", "string"]

    @property
    def required_params(self) -> List[str]:
        return ["text", "operation"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        text = context.get("text", "")
        operation = context.get("operation", "").lower()

        if not isinstance(text, str):
            text = str(text)

        operations = {
            "uppercase": lambda t: t.upper(),
            "lowercase": lambda t: t.lower(),
            "capitalize": lambda t: t.capitalize(),
            "title": lambda t: t.title(),
            "reverse": lambda t: t[::-1],
            "strip": lambda t: t.strip(),
            "word_count": lambda t: len(t.split()),
            "char_count": lambda t: len(t),
            "line_count": lambda t: len(t.splitlines()) if t else 0,
        }

        if operation not in operations:
            return SkillResult.failure(
                f"Unknown operation: {operation}. "
                f"Available: {', '.join(operations.keys())}"
            )

        try:
            result = operations[operation](text)
            return SkillResult.success(
                data=result,
                message=f"Applied {operation} to text",
                metadata={"original_length": len(text)}
            )
        except Exception as e:
            return SkillResult.failure(f"Text processing error: {e}")
