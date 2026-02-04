#!/usr/bin/env python3
"""
Custom skill example for the Agent Skill system.

This example demonstrates how to create your own custom skills.
"""

from typing import Any, Dict, List
from datetime import datetime
from agent_skill import Skill, SkillResult, SkillRegistry, SkillExecutor


class WeatherSkill(Skill):
    """
    A custom skill that provides weather information.

    Note: This is a mock implementation for demonstration purposes.
    In production, you would connect to a real weather API.
    """

    @property
    def name(self) -> str:
        return "weather"

    @property
    def description(self) -> str:
        return "Provides weather information for a given location"

    @property
    def tags(self) -> List[str]:
        return ["information", "weather", "external"]

    @property
    def required_params(self) -> List[str]:
        return ["location"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        location = context.get("location", "")

        # Mock weather data (in production, call a weather API)
        mock_weather = {
            "location": location,
            "temperature": 22,
            "unit": "celsius",
            "condition": "partly cloudy",
            "humidity": 65,
            "timestamp": datetime.now().isoformat(),
        }

        return SkillResult.success(
            data=mock_weather,
            message=f"Weather data retrieved for {location}",
            metadata={"source": "mock_api", "cached": False}
        )


class TaskManagerSkill(Skill):
    """
    A skill for managing tasks/todos.

    This skill maintains state across executions.
    """

    def __init__(self):
        self._tasks: List[Dict[str, Any]] = []
        self._next_id = 1

    @property
    def name(self) -> str:
        return "task_manager"

    @property
    def description(self) -> str:
        return "Manages a list of tasks (add, list, complete, delete)"

    @property
    def tags(self) -> List[str]:
        return ["productivity", "task", "utility"]

    @property
    def required_params(self) -> List[str]:
        return ["action"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        action = context.get("action", "").lower()

        if action == "add":
            title = context.get("title", "Untitled task")
            task = {
                "id": self._next_id,
                "title": title,
                "completed": False,
            }
            self._tasks.append(task)
            self._next_id += 1
            return SkillResult.success(
                data=task,
                message=f"Task added: {title}"
            )

        elif action == "list":
            return SkillResult.success(
                data=self._tasks.copy(),
                message=f"Found {len(self._tasks)} task(s)"
            )

        elif action == "complete":
            task_id = context.get("task_id")
            for task in self._tasks:
                if task["id"] == task_id:
                    task["completed"] = True
                    return SkillResult.success(
                        data=task,
                        message=f"Task {task_id} marked as complete"
                    )
            return SkillResult.failure(f"Task {task_id} not found")

        elif action == "delete":
            task_id = context.get("task_id")
            for i, task in enumerate(self._tasks):
                if task["id"] == task_id:
                    deleted = self._tasks.pop(i)
                    return SkillResult.success(
                        data=deleted,
                        message=f"Task {task_id} deleted"
                    )
            return SkillResult.failure(f"Task {task_id} not found")

        else:
            return SkillResult.failure(
                f"Unknown action: {action}. "
                "Available actions: add, list, complete, delete"
            )


def main():
    # Create registry and register custom skills
    registry = SkillRegistry()
    registry.register(WeatherSkill())
    registry.register(TaskManagerSkill())

    # Create executor
    executor = SkillExecutor(registry)

    # Use weather skill
    print("=" * 50)
    print("Weather Skill Demo")
    print("=" * 50)
    result = executor.run("weather", {"location": "San Francisco"})
    if result.is_success():
        weather = result.data
        print(f"Location: {weather['location']}")
        print(f"Temperature: {weather['temperature']}°{weather['unit'][0].upper()}")
        print(f"Condition: {weather['condition']}")
        print(f"Humidity: {weather['humidity']}%")

    # Use task manager skill
    print("\n" + "=" * 50)
    print("Task Manager Skill Demo")
    print("=" * 50)

    # Add tasks
    executor.run("task_manager", {"action": "add", "title": "Write documentation"})
    executor.run("task_manager", {"action": "add", "title": "Review pull request"})
    executor.run("task_manager", {"action": "add", "title": "Deploy to staging"})

    # List tasks
    result = executor.run("task_manager", {"action": "list"})
    print("Tasks:")
    for task in result.data:
        status = "✓" if task["completed"] else "○"
        print(f"  {status} [{task['id']}] {task['title']}")

    # Complete a task
    executor.run("task_manager", {"action": "complete", "task_id": 2})

    # List again
    print("\nAfter completing task 2:")
    result = executor.run("task_manager", {"action": "list"})
    for task in result.data:
        status = "✓" if task["completed"] else "○"
        print(f"  {status} [{task['id']}] {task['title']}")


if __name__ == "__main__":
    main()
