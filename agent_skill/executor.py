"""
Skill Executor for running agent skills with lifecycle management.
"""

import logging
from typing import Any, Callable, Dict, List, Optional
from .skill import Skill, SkillResult, SkillStatus
from .registry import SkillRegistry


logger = logging.getLogger(__name__)


class SkillExecutor:
    """
    Executor for running agent skills with lifecycle hooks.

    The executor provides a standardized way to run skills with
    pre/post execution hooks, validation, and error handling.

    Example:
        registry = SkillRegistry()
        registry.register(GreetingSkill())

        executor = SkillExecutor(registry)
        executor.add_pre_hook(lambda s, c: print(f"Running {s.name}"))

        result = executor.run("greeting", {"name": "Alice"})
    """

    def __init__(self, registry: SkillRegistry):
        """
        Initialize the executor with a skill registry.

        Args:
            registry: The skill registry to use for skill lookup.
        """
        self.registry = registry
        self._pre_hooks: List[Callable[[Skill, Dict[str, Any]], None]] = []
        self._post_hooks: List[Callable[[Skill, Dict[str, Any], SkillResult], None]] = []
        self._error_handlers: List[Callable[[Skill, Dict[str, Any], Exception], Optional[SkillResult]]] = []

    def add_pre_hook(self, hook: Callable[[Skill, Dict[str, Any]], None]) -> None:
        """
        Add a hook that runs before skill execution.

        Args:
            hook: Callable that receives (skill, context) before execution.
        """
        self._pre_hooks.append(hook)

    def add_post_hook(self, hook: Callable[[Skill, Dict[str, Any], SkillResult], None]) -> None:
        """
        Add a hook that runs after skill execution.

        Args:
            hook: Callable that receives (skill, context, result) after execution.
        """
        self._post_hooks.append(hook)

    def add_error_handler(
        self,
        handler: Callable[[Skill, Dict[str, Any], Exception], Optional[SkillResult]]
    ) -> None:
        """
        Add an error handler for skill execution failures.

        Args:
            handler: Callable that receives (skill, context, exception).
                     Can return a SkillResult to override the error result.
        """
        self._error_handlers.append(handler)

    def run(self, skill_name: str, context: Optional[Dict[str, Any]] = None) -> SkillResult:
        """
        Run a skill by name with the given context.

        Args:
            skill_name: Name of the skill to run.
            context: Parameters and state for the skill execution.

        Returns:
            SkillResult from the skill execution.
        """
        context = context or {}

        # Get the skill
        skill = self.registry.get(skill_name)
        if skill is None:
            return SkillResult.failure(f"Skill '{skill_name}' not found")

        return self.run_skill(skill, context)

    def run_skill(self, skill: Skill, context: Optional[Dict[str, Any]] = None) -> SkillResult:
        """
        Run a skill instance with the given context.

        Args:
            skill: The skill instance to run.
            context: Parameters and state for the skill execution.

        Returns:
            SkillResult from the skill execution.
        """
        context = context or {}

        # Validate
        validation_error = skill.validate(context)
        if validation_error:
            return SkillResult.failure(validation_error)

        # Run pre-hooks
        for hook in self._pre_hooks:
            try:
                hook(skill, context)
            except Exception as e:
                logger.warning(f"Pre-hook failed for {skill.name}: {e}")

        # Execute the skill
        try:
            logger.info(f"Executing skill: {skill.name}")
            result = skill.execute(context)

        except Exception as e:
            logger.error(f"Skill {skill.name} failed with error: {e}")

            # Try error handlers
            for handler in self._error_handlers:
                try:
                    handler_result = handler(skill, context, e)
                    if handler_result is not None:
                        result = handler_result
                        break
                except Exception as handler_error:
                    logger.warning(f"Error handler failed: {handler_error}")
            else:
                result = SkillResult.failure(
                    f"Skill execution failed: {str(e)}",
                    errors=[str(e)]
                )

        # Run post-hooks
        for hook in self._post_hooks:
            try:
                hook(skill, context, result)
            except Exception as e:
                logger.warning(f"Post-hook failed for {skill.name}: {e}")

        return result

    def run_multiple(
        self,
        skill_names: List[str],
        context: Optional[Dict[str, Any]] = None,
        stop_on_failure: bool = False
    ) -> Dict[str, SkillResult]:
        """
        Run multiple skills in sequence.

        Args:
            skill_names: List of skill names to run.
            context: Shared context for all skills.
            stop_on_failure: If True, stop execution on first failure.

        Returns:
            Dictionary mapping skill names to their results.
        """
        context = context or {}
        results: Dict[str, SkillResult] = {}

        for name in skill_names:
            result = self.run(name, context)
            results[name] = result

            if stop_on_failure and not result.is_success():
                break

        return results
