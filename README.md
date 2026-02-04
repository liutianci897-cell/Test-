# SkillForge

一个模块化的 AI Agent 技能系统，通过插件式架构提供可扩展的能力。

## 特性

- **模块化技能**：创建可复用、自包含的技能，接口清晰
- **技能注册中心**：集中管理、发现和组织技能
- **技能执行器**：支持生命周期钩子和错误处理
- **标签发现**：通过标签动态匹配和查找技能
- **类型安全**：完整的类型提示，提供更好的 IDE 支持

## 安装

```bash
pip install -e .
```

开发环境安装：
```bash
pip install -e ".[dev]"
```

## 快速开始

```python
from agent_skill import Skill, SkillResult, SkillRegistry, SkillExecutor
from agent_skill.skills import GreetingSkill, CalculatorSkill

# 创建注册中心并注册技能
registry = SkillRegistry()
registry.register(GreetingSkill())
registry.register(CalculatorSkill())

# 创建执行器
executor = SkillExecutor(registry)

# 运行技能
result = executor.run("greeting", {"name": "小明", "style": "formal"})
print(result.data)  # "Good day, 小明. It is a pleasure to meet you."

# 执行计算
result = executor.run("calculator", {"operation": "multiply", "a": 7, "b": 6})
print(result.data)  # 42
```

## 创建自定义技能

```python
from typing import Any, Dict, List
from agent_skill import Skill, SkillResult

class MyCustomSkill(Skill):
    @property
    def name(self) -> str:
        return "my_skill"

    @property
    def description(self) -> str:
        return "我的自定义技能描述"

    @property
    def tags(self) -> List[str]:
        return ["custom", "utility"]

    @property
    def required_params(self) -> List[str]:
        return ["input_data"]

    def execute(self, context: Dict[str, Any]) -> SkillResult:
        data = context.get("input_data")
        # 你的技能逻辑
        result = process(data)
        return SkillResult.success(data=result)
```

## 使用生命周期钩子

```python
executor = SkillExecutor(registry)

# 添加前置钩子（执行前）
executor.add_pre_hook(
    lambda skill, ctx: print(f"开始执行: {skill.name}")
)

# 添加后置钩子（执行后）
executor.add_post_hook(
    lambda skill, ctx, result: print(f"执行完成: {skill.name} - {result.status}")
)

# 添加错误处理器
executor.add_error_handler(
    lambda skill, ctx, error: SkillResult.failure(f"错误已处理: {error}")
)
```

## 内置技能

| 技能 | 说明 |
|------|------|
| **GreetingSkill** | 生成各种风格的个性化问候语 |
| **CalculatorSkill** | 执行数学运算（加减乘除、幂运算、取模） |
| **TextProcessorSkill** | 文本处理（大小写转换、反转、字数统计等） |

## 项目结构

```
agent_skill/
├── __init__.py          # 包导出
├── skill.py             # Skill 基类和 SkillResult
├── registry.py          # SkillRegistry 技能注册中心
├── executor.py          # SkillExecutor 技能执行器
└── skills/              # 内置技能
    ├── greeting.py      # 问候技能
    ├── calculator.py    # 计算器技能
    └── text_processor.py # 文本处理技能
```

## 运行测试

```bash
pytest
```

## 许可证

MIT
