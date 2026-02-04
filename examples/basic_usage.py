#!/usr/bin/env python3
"""
Basic usage example for the Agent Skill system.

This example demonstrates how to:
1. Create and register skills
2. Execute skills using the executor
3. Use lifecycle hooks for logging
"""

import logging
from agent_skill import Skill, SkillResult, SkillRegistry, SkillExecutor
from agent_skill.skills import GreetingSkill, CalculatorSkill, TextProcessorSkill

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def main():
    # Create a skill registry
    registry = SkillRegistry()

    # Register built-in skills
    registry.register(GreetingSkill())
    registry.register(CalculatorSkill())
    registry.register(TextProcessorSkill())

    print(f"Registered {len(registry)} skills: {registry.list_names()}\n")

    # Create an executor
    executor = SkillExecutor(registry)

    # Add a pre-hook for logging
    executor.add_pre_hook(
        lambda skill, ctx: print(f">>> Starting: {skill.name}")
    )

    # Add a post-hook for logging results
    executor.add_post_hook(
        lambda skill, ctx, result: print(f"<<< Finished: {skill.name} - {result.status.value}\n")
    )

    # Example 1: Run the greeting skill
    print("=" * 50)
    print("Example 1: Greeting Skill")
    print("=" * 50)
    result = executor.run("greeting", {"name": "Alice", "style": "formal"})
    print(f"Result: {result.data}")

    # Example 2: Run the calculator skill
    print("=" * 50)
    print("Example 2: Calculator Skill")
    print("=" * 50)
    result = executor.run("calculator", {"operation": "multiply", "a": 7, "b": 6})
    print(f"Result: {result.data}")

    # Example 3: Run the text processor skill
    print("=" * 50)
    print("Example 3: Text Processor Skill")
    print("=" * 50)
    result = executor.run("text_processor", {"text": "hello world", "operation": "uppercase"})
    print(f"Result: {result.data}")

    # Example 4: Run multiple skills
    print("=" * 50)
    print("Example 4: Running Multiple Skills")
    print("=" * 50)
    results = executor.run_multiple(
        ["greeting", "calculator", "text_processor"],
        context={
            "name": "Bob",
            "operation": "add",
            "a": 10,
            "b": 20,
            "text": "Agent Skills are Powerful",
        }
    )
    for name, result in results.items():
        print(f"  {name}: {result.data}")

    # Example 5: Find skills by tag
    print("\n" + "=" * 50)
    print("Example 5: Finding Skills by Tag")
    print("=" * 50)
    utility_skills = registry.find_by_tag("utility")
    print(f"Skills with 'utility' tag: {[s.name for s in utility_skills]}")


if __name__ == "__main__":
    main()
