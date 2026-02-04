"""
Base Skill class and result types for the Agent Skill system.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional
from enum import Enum


class SkillStatus(Enum):
    """Status of a skill execution."""
    SUCCESS = "success"
    FAILURE = "failure"
    PENDING = "pending"
    CANCELLED = "cancelled"


@dataclass
class SkillResult:
    """Result returned from a skill execution."""
    status: SkillStatus
    data: Any = None
    message: str = ""
    errors: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    @classmethod
    def success(cls, data: Any = None, message: str = "Skill executed successfully") -> "SkillResult":
        """Create a successful result."""
        return cls(status=SkillStatus.SUCCESS, data=data, message=message)

    @classmethod
    def failure(cls, message: str, errors: Optional[List[str]] = None) -> "SkillResult":
        """Create a failure result."""
        return cls(
            status=SkillStatus.FAILURE,
            message=message,
            errors=errors or [message]
        )

    def is_success(self) -> bool:
        """Check if the result indicates success."""
        return self.status == SkillStatus.SUCCESS


class Skill(ABC):
    """
    Abstract base class for all agent skills.

    A skill represents a discrete capability that an agent can perform.
    Skills are modular, reusable, and can be composed together.

    Example:
        class GreetingSkill(Skill):
            @property
            def name(self) -> str:
                return "greeting"

            @property
            def description(self) -> str:
                return "Generates friendly greetings"

            def execute(self, context: Dict[str, Any]) -> SkillResult:
                name = context.get("name", "World")
                return SkillResult.success(f"Hello, {name}!")
    """

    @property
    @abstractmethod
    def name(self) -> str:
        """Unique identifier for the skill."""
        pass

    @property
    @abstractmethod
    def description(self) -> str:
        """Human-readable description of what the skill does."""
        pass

    @property
    def version(self) -> str:
        """Version of the skill."""
        return "1.0.0"

    @property
    def tags(self) -> List[str]:
        """Tags for categorizing the skill."""
        return []

    @property
    def required_params(self) -> List[str]:
        """List of required parameters for this skill."""
        return []

    @property
    def optional_params(self) -> List[str]:
        """List of optional parameters for this skill."""
        return []

    def validate(self, context: Dict[str, Any]) -> Optional[str]:
        """
        Validate the context before execution.

        Returns None if valid, or an error message if invalid.
        """
        for param in self.required_params:
            if param not in context:
                return f"Missing required parameter: {param}"
        return None

    @abstractmethod
    def execute(self, context: Dict[str, Any]) -> SkillResult:
        """
        Execute the skill with the given context.

        Args:
            context: Dictionary containing parameters and state for execution.

        Returns:
            SkillResult indicating the outcome of the execution.
        """
        pass

    def __repr__(self) -> str:
        return f"<Skill: {self.name} v{self.version}>"
