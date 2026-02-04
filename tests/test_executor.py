"""Tests for the SkillExecutor."""

import pytest
from agent_skill import Skill, SkillResult, SkillRegistry, SkillExecutor
from agent_skill.skill import SkillStatus


class MockSkill(Skill):
    def __init__(self, name: str = "mock", should_fail: bool = False):
        self._name = name
        self._should_fail = should_fail

    @property
    def name(self):
        return self._name

    @property
    def description(self):
        return "Mock skill"

    @property
    def required_params(self):
        return ["input"]

    def execute(self, context):
        if self._should_fail:
            raise RuntimeError("Intentional failure")
        return SkillResult.success(data=context.get("input", "").upper())


class TestSkillExecutor:
    def test_run_skill_by_name(self):
        registry = SkillRegistry()
        registry.register(MockSkill())
        executor = SkillExecutor(registry)

        result = executor.run("mock", {"input": "hello"})
        assert result.is_success()
        assert result.data == "HELLO"

    def test_run_nonexistent_skill(self):
        registry = SkillRegistry()
        executor = SkillExecutor(registry)

        result = executor.run("nonexistent", {})
        assert not result.is_success()
        assert "not found" in result.message

    def test_run_skill_validation_failure(self):
        registry = SkillRegistry()
        registry.register(MockSkill())
        executor = SkillExecutor(registry)

        result = executor.run("mock", {})  # Missing required 'input'
        assert not result.is_success()
        assert "Missing required parameter" in result.message

    def test_run_skill_instance(self):
        registry = SkillRegistry()
        executor = SkillExecutor(registry)
        skill = MockSkill()

        result = executor.run_skill(skill, {"input": "test"})
        assert result.is_success()
        assert result.data == "TEST"

    def test_pre_hook_called(self):
        registry = SkillRegistry()
        registry.register(MockSkill())
        executor = SkillExecutor(registry)

        hook_called = []
        executor.add_pre_hook(lambda s, c: hook_called.append((s.name, c)))

        executor.run("mock", {"input": "data"})
        assert len(hook_called) == 1
        assert hook_called[0][0] == "mock"

    def test_post_hook_called(self):
        registry = SkillRegistry()
        registry.register(MockSkill())
        executor = SkillExecutor(registry)

        hook_called = []
        executor.add_post_hook(lambda s, c, r: hook_called.append((s.name, r.data)))

        executor.run("mock", {"input": "data"})
        assert len(hook_called) == 1
        assert hook_called[0] == ("mock", "DATA")

    def test_error_handler(self):
        registry = SkillRegistry()
        registry.register(MockSkill(should_fail=True))
        executor = SkillExecutor(registry)

        custom_result = SkillResult.failure("Custom error handling")
        executor.add_error_handler(lambda s, c, e: custom_result)

        result = executor.run("mock", {"input": "test"})
        assert result is custom_result

    def test_skill_exception_without_handler(self):
        registry = SkillRegistry()
        registry.register(MockSkill(should_fail=True))
        executor = SkillExecutor(registry)

        result = executor.run("mock", {"input": "test"})
        assert not result.is_success()
        assert "Intentional failure" in result.errors[0]

    def test_run_multiple_skills(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1"))
        registry.register(MockSkill("skill2"))
        executor = SkillExecutor(registry)

        results = executor.run_multiple(
            ["skill1", "skill2"],
            {"input": "test"}
        )
        assert len(results) == 2
        assert results["skill1"].is_success()
        assert results["skill2"].is_success()

    def test_run_multiple_stop_on_failure(self):
        registry = SkillRegistry()
        registry.register(MockSkill("skill1", should_fail=True))
        registry.register(MockSkill("skill2"))
        executor = SkillExecutor(registry)

        results = executor.run_multiple(
            ["skill1", "skill2"],
            {"input": "test"},
            stop_on_failure=True
        )
        assert len(results) == 1
        assert "skill1" in results
        assert not results["skill1"].is_success()
