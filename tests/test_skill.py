"""Tests for the Skill base class and SkillResult."""

import pytest
from agent_skill import Skill, SkillResult
from agent_skill.skill import SkillStatus


class ConcreteSkill(Skill):
    """A concrete implementation for testing."""

    @property
    def name(self) -> str:
        return "test_skill"

    @property
    def description(self) -> str:
        return "A test skill"

    @property
    def required_params(self):
        return ["required_param"]

    def execute(self, context):
        return SkillResult.success(data=context.get("required_param"))


class TestSkillResult:
    def test_success_result(self):
        result = SkillResult.success(data="test_data", message="Success!")
        assert result.status == SkillStatus.SUCCESS
        assert result.data == "test_data"
        assert result.message == "Success!"
        assert result.is_success() is True

    def test_failure_result(self):
        result = SkillResult.failure(message="Failed!", errors=["Error 1", "Error 2"])
        assert result.status == SkillStatus.FAILURE
        assert result.message == "Failed!"
        assert result.errors == ["Error 1", "Error 2"]
        assert result.is_success() is False

    def test_failure_result_default_errors(self):
        result = SkillResult.failure(message="Something went wrong")
        assert result.errors == ["Something went wrong"]


class TestSkill:
    def test_skill_properties(self):
        skill = ConcreteSkill()
        assert skill.name == "test_skill"
        assert skill.description == "A test skill"
        assert skill.version == "1.0.0"
        assert skill.tags == []

    def test_skill_validation_passes(self):
        skill = ConcreteSkill()
        error = skill.validate({"required_param": "value"})
        assert error is None

    def test_skill_validation_fails_missing_param(self):
        skill = ConcreteSkill()
        error = skill.validate({})
        assert error == "Missing required parameter: required_param"

    def test_skill_execute(self):
        skill = ConcreteSkill()
        result = skill.execute({"required_param": "test_value"})
        assert result.is_success()
        assert result.data == "test_value"

    def test_skill_repr(self):
        skill = ConcreteSkill()
        assert repr(skill) == "<Skill: test_skill v1.0.0>"
