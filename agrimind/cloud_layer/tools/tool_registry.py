from typing import Dict, Any, Callable
from dataclasses import dataclass


@dataclass
class ToolDefinition:
    name: str
    description: str
    parameters: Dict[str, Any]
    func: Callable


class ToolRegistry:
    def __init__(self):
        self.tools: Dict[str, ToolDefinition] = {}

    def register(self, name: str, description: str, parameters: Dict[str, Any], func: Callable):
        self.tools[name] = ToolDefinition(
            name=name,
            description=description,
            parameters=parameters,
            func=func
        )

    def get_tool(self, name: str) -> ToolDefinition:
        return self.tools.get(name)

    def list_tools(self) -> list[ToolDefinition]:
        return list(self.tools.values())
