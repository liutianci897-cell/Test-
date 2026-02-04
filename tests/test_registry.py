"""Tests for the SkillRegistry."""

import pytest
from agent_skill import Skill, SkillResult, SkillRegistry


class MockSkill(Skill):
    def __init__(self, name: str, tags=None):
        self._name = name
        self._tags = tags or []

    @property
    def name(self):
        return self._name

    @property
    def description(self):
        return f"Mock skill: {self._name}"

    @property
    def tags(self):
        return self._tags

    def execute(self, context):
        return SkillResult.success(data=self._name)


class TestSkillRegistry:
    def test_register_skill(self):
        registry = SkillRegistry()
        skill = MockSkill("test")
        registry.register(skill)
        assert registry.has("test")
        assert len(registry) == 1

    def test_register_duplicate_raises(self):
        registry = SkillRegistry()
        registry.register(MockSkill("test"))
        with pytest.raises(ValueError, match="already registered"):
            registry.register(MockSkill("test"))

    def test_get_skill(self):
        registry = SkillRegistry()
        skill = MockSkill("test")
        registry.register(skill)
        retrieved = registry.get("test")
        assert retrieved is skill

    def test_get_nonexistent_returns_none(self):
        registry = SkillRegistry()
        assert registry.get("nonexistent") is None

    def test_unregister_skill(self):
        registry = SkillRegistry()
        registry.register(MockSkill("test"))
        result = registry.unregister("test")
        assert result is True
        assert registry.has("test") is False

    def test_unregister_nonexistent(self):
        registry = SkillRegistry()
        result = registry.unregister("nonexistent")
        assert result is False

    def test_list_all(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1"))
        registry.register(MockSkill("skill2"))
        skills = registry.list_all()
        assert len(skills) == 2

    def test_list_names(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1"))
        registry.register(MockSkill("skill2"))
        names = registry.list_names()
        assert set(names) == {"skill1", "skill2"}

    def test_find_by_tag(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1", ["tag1", "tag2"]))
        registry.register(MockSkill("skill2", ["tag2", "tag3"]))
        registry.register(MockSkill("skill3", ["tag3"]))

        result = registry.find_by_tag("tag2")
        names = [s.name for s in result]
        assert set(names) == {"skill1", "skill2"}

    def test_find_by_tags_any(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1", ["tag1"]))
        registry.register(MockSkill("skill2", ["tag2"]))
        registry.register(MockSkill("skill3", ["tag3"]))

        result = registry.find_by_tags(["tag1", "tag2"], match_all=False)
        names = [s.name for s in result]
        assert set(names) == {"skill1", "skill2"}

    def test_find_by_tags_all(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1", ["tag1", "tag2"]))
        registry.register(MockSkill("skill2", ["tag2"]))
        registry.register(MockSkill("skill3", ["tag1", "tag2", "tag3"]))

        result = registry.find_by_tags(["tag1", "tag2"], match_all=True)
        names = [s.name for s in result]
        assert set(names) == {"skill1", "skill3"}

    def test_clear(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1"))
        registry.register(MockSkill("skill2"))
        registry.clear()
        assert len(registry) == 0

    def test_contains(self):
        registry = SkillRegistry()
        registry.register(MockSkill("test"))
        assert "test" in registry
        assert "nonexistent" not in registry
