from typing import Dict, Any, Callable
from dataclasses import dataclass


@dataclass
class ToolCall:
    tool_name: str
    parameters: Dict[str, Any]


@dataclass
class ToolResult:
    tool_name: str
    success: bool
    data: Dict[str, Any] = None
    error: str = None


class ToolManager:
    def __init__(self):
        self.tools: Dict[str, Callable] = {}

    def register_tool(self, name: str, func: Callable):
        self.tools[name] = func

    def execute(self, call: ToolCall) -> ToolResult:
        if call.tool_name not in self.tools:
            return ToolResult(
                tool_name=call.tool_name,
                success=False,
                error=f"Tool '{call.tool_name}' not found"
            )
        
        try:
            result = self.tools[call.tool_name](**call.parameters)
            return ToolResult(
                tool_name=call.tool_name,
                success=True,
                data=result if isinstance(result, dict) else {"result": result}
            )
        except Exception as e:
            return ToolResult(
                tool_name=call.tool_name,
                success=False,
                error=str(e)
            )

    def list_tools(self) -> list[str]:
        return list(self.tools.keys())
