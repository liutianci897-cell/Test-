# Agent Skill

A modular skill system for AI agents that enables extensible capabilities through a plugin-based architecture.

## Features

- **Modular Skills**: Create reusable, self-contained skills with clear interfaces
- **Skill Registry**: Centralized management for discovering and organizing skills
- **Skill Executor**: Execute skills with lifecycle hooks and error handling
- **Tag-based Discovery**: Find skills by tags for dynamic capability matching
- **Type-safe**: Full type hints for better IDE support and code quality

## Installation

```bash
pip install -e .
```

For development:
```bash
pip install -e ".[dev]"
```

## Quick Start

```python
from agent_skill import Skill, SkillResult, SkillRegistry, SkillExecutor
from agent_skill.skills import GreetingSkill, CalculatorSkill

# Create a registry and register skills
registry = SkillRegistry()
registry.register(GreetingSkill())
registry.register(CalculatorSkill())

# Create an executor
executor = SkillExecutor(registry)

# Run a skill
result = executor.run("greeting", {"name": "Alice", "style": "formal"})
print(result.data)  # "Good day, Alice. It is a pleasure to meet you."

# Run calculations
result = executor.run("calculator", {"operation": "multiply", "a": 7, "b": 6})
print(result.data)  # 42
```

## Creating Custom Skills

```python
from typing import Any, Dict, List
from agent_skill import Skill, SkillResult

class MyCustomSkill(Skill):
    @property
    def name(self) -> str:
        return "my_skill"

    @property
    def description(self) -> str:
        return "Description of what my skill does"

    @property
    def tags(self) -> List[str]:
        return ["custom", "utility"]

    @property
    def required_params(self) -> List[str]:
        return ["input_data"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        data = context.get("input_data")
        # Your skill logic here
        result = process(data)
        return SkillResult.success(data=result)
```

## Using Lifecycle Hooks

```python
executor = SkillExecutor(registry)

# Add logging hooks
executor.add_pre_hook(
    lambda skill, ctx: print(f"Starting: {skill.name}")
)

executor.add_post_hook(
    lambda skill, ctx, result: print(f"Finished: {skill.name} - {result.status}")
)

# Add error handling
executor.add_error_handler(
    lambda skill, ctx, error: SkillResult.failure(f"Handled: {error}")
)
```

## Built-in Skills

- **GreetingSkill**: Generate personalized greetings in various styles
- **CalculatorSkill**: Perform mathematical operations
- **TextProcessorSkill**: Text manipulation (uppercase, reverse, word count, etc.)

## Project Structure

```
agent_skill/
├── __init__.py          # Package exports
├── skill.py             # Base Skill class and SkillResult
├── registry.py          # SkillRegistry for managing skills
├── executor.py          # SkillExecutor for running skills
└── skills/              # Built-in skills
    ├── greeting.py
    ├── calculator.py
    └── text_processor.py
```

## Running Tests

```bash
pytest
```

## License

MIT
