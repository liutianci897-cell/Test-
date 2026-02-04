"""
Agent Skill Module

A modular skill system for AI agents that enables
extensible capabilities through a plugin-based architecture.
"""

from .skill import Skill, SkillResult
from .registry import SkillRegistry
from .executor import SkillExecutor

__version__ = "1.0.0"
__all__ = ["Skill", "SkillResult", "SkillRegistry", "SkillExecutor"]
