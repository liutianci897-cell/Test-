"""
SkillForge - AI Agent 技能系统

一个模块化的 AI Agent 技能系统，通过插件式架构提供可扩展的能力。
"""

from .skill import Skill, SkillResult
from .registry import SkillRegistry
from .executor import SkillExecutor

__version__ = "1.0.0"
__all__ = ["Skill", "SkillResult", "SkillRegistry", "SkillExecutor"]
