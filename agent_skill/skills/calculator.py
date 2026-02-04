"""
Calculator Skill - A skill for performing mathematical calculations.
"""

import operator
from typing import Any, Dict, List
from ..skill import Skill, SkillResult


class CalculatorSkill(Skill):
    """
    A skill that performs basic mathematical operations.

    Example:
        skill = CalculatorSkill()
        result = skill.execute({"operation": "add", "a": 5, "b": 3})
        print(result.data)  # 8
    """

    OPERATIONS = {
        "add": operator.add,
        "subtract": operator.sub,
        "multiply": operator.mul,
        "divide": operator.truediv,
        "power": operator.pow,
        "modulo": operator.mod,
    }

    @property
    def name(self) -> str:
        return "calculator"

    @property
    def description(self) -> str:
        return "Performs mathematical calculations (add, subtract, multiply, divide, power, modulo)"

    @property
    def tags(self) -> List[str]:
        return ["math", "utility", "calculation"]

    @property
    def required_params(self) -> List[str]:
        return ["operation", "a", "b"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        operation = context.get("operation", "").lower()
        a = context.get("a")
        b = context.get("b")

        if operation not in self.OPERATIONS:
            return SkillResult.failure(
                f"Unknown operation: {operation}. "
                f"Available: {', '.join(self.OPERATIONS.keys())}"
            )

        try:
            a = float(a)
            b = float(b)
        except (TypeError, ValueError) as e:
            return SkillResult.failure(f"Invalid number format: {e}")

        if operation == "divide" and b == 0:
            return SkillResult.failure("Division by zero is not allowed")

        try:
            result = self.OPERATIONS[operation](a, b)

            # Convert to int if it's a whole number
            if result == int(result):
                result = int(result)

            return SkillResult.success(
                data=result,
                message=f"Calculated: {a} {operation} {b} = {result}"
            )
        except Exception as e:
            return SkillResult.failure(f"Calculation error: {e}")
