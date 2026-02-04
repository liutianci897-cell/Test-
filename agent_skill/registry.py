"""
Skill Registry for managing and discovering agent skills.
"""

from typing import Dict, List, Optional, Type
from .skill import Skill


class SkillRegistry:
    """
    Registry for managing agent skills.

    The registry provides a central place to register, discover,
    and retrieve skills by name or tags.

    Example:
        registry = SkillRegistry()
        registry.register(GreetingSkill())
        registry.register(CalculatorSkill())

        skill = registry.get("greeting")
        skills = registry.find_by_tag("utility")
    """

    def __init__(self):
        self._skills: Dict[str, Skill] = {}

    def register(self, skill: Skill) -> None:
        """
        Register a skill with the registry.

        Args:
            skill: The skill instance to register.

        Raises:
            ValueError: If a skill with the same name is already registered.
        """
        if skill.name in self._skills:
            raise ValueError(f"Skill '{skill.name}' is already registered")
        self._skills[skill.name] = skill

    def unregister(self, name: str) -> bool:
        """
        Remove a skill from the registry.

        Args:
            name: The name of the skill to remove.

        Returns:
            True if the skill was removed, False if it wasn't found.
        """
        if name in self._skills:
            del self._skills[name]
            return True
        return False

    def get(self, name: str) -> Optional[Skill]:
        """
        Get a skill by name.

        Args:
            name: The name of the skill to retrieve.

        Returns:
            The skill if found, None otherwise.
        """
        return self._skills.get(name)

    def has(self, name: str) -> bool:
        """Check if a skill is registered."""
        return name in self._skills

    def list_all(self) -> List[Skill]:
        """Get all registered skills."""
        return list(self._skills.values())

    def list_names(self) -> List[str]:
        """Get names of all registered skills."""
        return list(self._skills.keys())

    def find_by_tag(self, tag: str) -> List[Skill]:
        """
        Find all skills with a specific tag.

        Args:
            tag: The tag to search for.

        Returns:
            List of skills that have the specified tag.
        """
        return [skill for skill in self._skills.values() if tag in skill.tags]

    def find_by_tags(self, tags: List[str], match_all: bool = False) -> List[Skill]:
        """
        Find skills by multiple tags.

        Args:
            tags: List of tags to search for.
            match_all: If True, skills must have all tags. If False, any tag matches.

        Returns:
            List of matching skills.
        """
        if match_all:
            return [
                skill for skill in self._skills.values()
                if all(tag in skill.tags for tag in tags)
            ]
        else:
            return [
                skill for skill in self._skills.values()
                if any(tag in skill.tags for tag in tags)
            ]

    def clear(self) -> None:
        """Remove all skills from the registry."""
        self._skills.clear()

    def __len__(self) -> int:
        return len(self._skills)

    def __contains__(self, name: str) -> bool:
        return name in self._skills

    def __repr__(self) -> str:
        return f"<SkillRegistry: {len(self._skills)} skills>"
